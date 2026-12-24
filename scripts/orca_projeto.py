"""Gera um projeto do OrcaSlicer (.3mf) pronto para auditar e imprimir.

O .3mf leva as peças arrumadas na mesa e os perfis completos de impressora,
filamento e processo. Por padrão já sai fatiado (valida tudo e dá tempo/peso).

Exemplo:
  python orca_projeto.py --impressora "Creality Ender-3 V3 KE 0.4 nozzle" \
      --filamento "Creality Generic PETG @Ender-3V3-all" \
      --processo "0.20mm Standard @Creality Ender3V3KE" \
      --ajuste wall_loops=4 --ajuste sparse_infill_density=25% \
      --mesa "High Temp Plate" --suporte --saida Mesa1.3mf peca.stl

Armadilhas que o script resolve (todas aconteceram de verdade):
  - a linha de comando recusa perfil de usuário sem perfil completo (erro -5);
  - perfil achatado sem 'inherits' é dado como incompatível (erro -17);
  - sem 'curr_bed_type' a mesa vira "Cool Plate" e a temperatura da mesa muda;
  - 'different_settings_to_system' vazio faz a interface voltar ao perfil de fábrica.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orca_perfis import Perfis, diferencas_do_sistema, pasta_orca, pasta_usuario_orca  # noqa: E402

ERROS_CLI = {
    -5: 'arquivo de configuração inválido (perfil incompleto ou sem "type")',
    -17: 'processo incompatível com a impressora (confira "inherits" e compatible_printers)',
}


def preparar(perfis, tipo, nome, ajustes=None, novo_nome=None):
    dados, eh_usuario = perfis.achar(tipo, nome)
    completo = perfis.achatar(dados, tipo)
    pai_sistema = dados['inherits'] if eh_usuario else dados['name']
    completo['inherits'] = pai_sistema  # a CLI checa compatibilidade pelo pai de sistema
    completo['from'] = 'User'
    if novo_nome or not eh_usuario or ajustes:
        completo['name'] = novo_nome or f'{nome} (projeto)'  # não confundir com o perfil salvo de mesmo nome
    if ajustes:
        completo.update(ajustes)
    id_chave = {'machine': 'printer_settings_id', 'process': 'print_settings_id'}.get(tipo)
    if id_chave:
        completo[id_chave] = completo['name']
    else:
        completo['filament_settings_id'] = [completo['name']]
    return completo


def corrigir_diferencas(caminho_3mf, perfis, proc_usado=(), fil_usado=()):
    with zipfile.ZipFile(caminho_3mf) as z:
        cfg = json.loads(z.read('Metadata/project_settings.config'))
        itens = [(i, z.read(i.filename)) for i in z.infolist()]
    proc, *fils, maq = cfg['inherits_group']
    listas = [diferencas_do_sistema(cfg, perfis.sistema_achatado('process', proc), proc_usado)]
    listas += [diferencas_do_sistema(cfg, perfis.sistema_achatado('filament', f), fil_usado) for f in fils]
    listas.append(diferencas_do_sistema(cfg, perfis.sistema_achatado('machine', maq)))
    cfg['different_settings_to_system'] = [';'.join(x) for x in listas]
    tmp = caminho_3mf + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as out:
        for info, dados in itens:
            if info.filename == 'Metadata/project_settings.config':
                dados = json.dumps(cfg, indent=4, ensure_ascii=False).encode('utf-8')
            out.writestr(info, dados)
    shutil.move(tmp, caminho_3mf)
    return listas


def inserir_pausas(caminho_3mf, alturas):
    """Pausa antes da camada que termina em cada Z: no gcode já fatiado e no projeto (o Orca mantém ao fatiar de novo)."""
    import hashlib
    with zipfile.ZipFile(caminho_3mf) as z:
        cfg = json.loads(z.read('Metadata/project_settings.config'))
        gcode = z.read('Metadata/plate_1.gcode').decode() if 'Metadata/plate_1.gcode' in z.namelist() else None
    cmd = cfg.get('machine_pause_gcode') or 'M601'
    camadas = ''.join(f'<layer top_z="{zz:g}" type="1" extruder="1" color="" extra="" gcode="{cmd}"/>\n'
                      for zz in alturas)
    xml = ('<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_layer>\n<plate>\n<plate_info id="1"/>\n'
           + camadas + '<mode value="SingleExtruder"/>\n</plate>\n</custom_gcodes_per_layer>\n')
    novos = {'Metadata/custom_gcode_per_layer.xml': xml.encode()}
    if gcode is not None:
        for zz in alturas:
            marca = f';LAYER_CHANGE\n;Z:{zz:g}\n'
            if marca not in gcode:
                raise SystemExit(f'ERRO: não achei a camada Z={zz:g} no gcode')
            gcode = gcode.replace(marca, f';PAUSE_PRINT\nM117 Pausa em Z={zz:g}\n{cmd}\n' + marca, 1)
        novos['Metadata/plate_1.gcode'] = gcode.encode()
        novos['Metadata/plate_1.gcode.md5'] = hashlib.md5(novos['Metadata/plate_1.gcode']).hexdigest().upper().encode()
    tmp = caminho_3mf + '.tmp'
    with zipfile.ZipFile(caminho_3mf) as z, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as out:
        for info in z.infolist():
            if info.filename not in novos:
                out.writestr(info, z.read(info.filename))
        for nome, dados in novos.items():
            out.writestr(nome, dados)
    shutil.move(tmp, caminho_3mf)


def resumo(caminho_3mf):
    with zipfile.ZipFile(caminho_3mf) as z:
        cfg = json.loads(z.read('Metadata/project_settings.config'))
        info = z.read('Metadata/slice_info.config').decode(errors='ignore')
        gcodes = [n for n in z.namelist() if n.endswith('.gcode')]
        gc = z.read(gcodes[0]).decode(errors='ignore') if gcodes else ''
    r = {k: cfg.get(k) for k in ('printer_settings_id', 'print_settings_id', 'filament_settings_id', 'curr_bed_type',
                                 'layer_height', 'wall_loops', 'sparse_infill_density', 'sparse_infill_pattern',
                                 'brim_type', 'brim_width', 'enable_support', 'support_type')}
    if gc:
        tempo = re.search(r'key="prediction" value="([\d.]+)"', info)
        peso = re.search(r'key="weight" value="([\d.]+)"', info)
        seg = float(tempo.group(1)) if tempo else 0
        r['tempo'] = '%dh%02d' % (seg // 3600, seg % 3600 // 60)
        r['peso_g'] = peso.group(1) if peso else '?'
        r['mesa_gcode'] = (re.findall(r'\nM190 S(\d+)', gc) or ['?'])[0]
        r['bico_gcode'] = (re.findall(r'\nM109 S(\d+)', gc) or ['?'])[0]
        r['linhas_de_suporte'] = len(re.findall(r';TYPE:Support', gc))
        r['pecas_fatiadas'] = len(re.findall(r'<object identify_id', info))
    return r


def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--impressora', required=True, help='nome do perfil de impressora (usuário ou sistema)')
    ap.add_argument('--filamento', required=True)
    ap.add_argument('--processo', required=True)
    ap.add_argument('--ajuste', action='append', default=[], metavar='CHAVE=VALOR', help='sobrescreve no processo')
    ap.add_argument('--ajuste-filamento', action='append', default=[], metavar='CHAVE=VALOR',
                    help='sobrescreve no filamento (ex.: hot_plate_temp=78)')
    ap.add_argument('--nome-processo', default=None, help='nome do processo gravado no projeto')
    ap.add_argument('--nome-filamento', default=None,
                    help='nome do filamento no projeto (use o do perfil salvo quando ele receber os mesmos ajustes)')
    ap.add_argument('--suporte', action='store_true', help='suporte em árvore, só na mesa')
    ap.add_argument('--mesa', default='High Temp Plate', help='tipo de mesa (define a temperatura usada)')
    ap.add_argument('--sem-fatiar', action='store_true')
    ap.add_argument('--manter-posicao', action='store_true',
                    help='usa a posição que já está nos STLs (saída do encaixar_mesa.py) em vez de arrumar a mesa')
    ap.add_argument('--pausa', action='append', type=float, default=[], metavar='Z',
                    help='pausa antes de imprimir a camada que termina em Z mm (ex.: pôr ímã num bolso fechado)')
    ap.add_argument('--abrir', action='store_true',
                    help='abre o projeto na interface do Orca para a auditoria; imprimir é sempre o usuário quem decide')
    ap.add_argument('--orca-usuario', default=None, help='pasta de perfis de usuário (padrão: detecta)')
    ap.add_argument('--saida', required=True, help='arquivo .3mf de saída')
    ap.add_argument('stls', nargs='+')
    a = ap.parse_args(argv)

    perfis = Perfis(pasta_usuario=a.orca_usuario or pasta_usuario_orca())
    ajustes = dict(x.split('=', 1) for x in a.ajuste)
    if a.suporte:
        ajustes.update(enable_support='1', support_type='tree(auto)', support_on_build_plate_only='1')
    maq = preparar(perfis, 'machine', a.impressora)
    proc = preparar(perfis, 'process', a.processo, ajustes, a.nome_processo)
    aj_fil = {k: [v] for k, v in (x.split('=', 1) for x in a.ajuste_filamento)}  # chaves de filamento são listas
    fil = preparar(perfis, 'filament', a.filamento, aj_fil, a.nome_filamento)
    proc['compatible_printers'] = [maq['inherits'], maq['name']]
    proc['compatible_printers_condition'] = ''
    fil['compatible_printers'], fil['compatible_printers_condition'] = [], ''
    for p in (maq, proc):
        p['curr_bed_type'] = a.mesa

    saida = os.path.abspath(a.saida)
    with tempfile.TemporaryDirectory() as tmp:
        arqs = {}
        for nome, dados in (('maquina', maq), ('processo', proc), ('filamento', fil)):
            arqs[nome] = os.path.join(tmp, nome + '.json')
            with open(arqs[nome], 'w', encoding='utf-8') as f:
                json.dump(dados, f, ensure_ascii=False, indent=1)
        cmd = [os.path.join(pasta_orca(), 'orca-slicer.exe'),
               '--load-settings', f"{arqs['maquina']};{arqs['processo']}",
               '--load-filaments', arqs['filamento'], '--arrange', '0' if a.manter_posicao else '1']
        if not a.sem_fatiar and not a.manter_posicao:
            cmd += ['--slice', '0']
        # O Orca solta G-code e log na pasta de saída e na pasta atual: trabalha no temporário, só o .3mf sai.
        cmd += ['--outputdir', tmp, '--export-3mf', os.path.basename(saida)]
        cmd += [os.path.abspath(s) for s in a.stls]
        r = subprocess.run(cmd, capture_output=True, text=True, errors='ignore', cwd=tmp)
        gerado = os.path.join(tmp, os.path.basename(saida))
        if a.manter_posicao and r.returncode == 0 and os.path.exists(gerado):
            # STL sem arrumar não é ligado à mesa: a segunda passada, sobre o próprio projeto, liga e fatia.
            fatiar = [] if a.sem_fatiar else ['--slice', '0']
            r = subprocess.run([cmd[0], '--arrange', '0', *fatiar, '--outputdir', tmp, '--export-3mf', 'passo2.3mf',
                                gerado], capture_output=True, text=True, errors='ignore', cwd=tmp)
            os.remove(gerado)
            if os.path.exists(os.path.join(tmp, 'passo2.3mf')):
                shutil.move(os.path.join(tmp, 'passo2.3mf'), gerado)
        if os.path.exists(gerado):
            os.makedirs(os.path.dirname(saida), exist_ok=True)
            shutil.move(gerado, saida)
    codigo = r.returncode if r.returncode < 2**31 else r.returncode - 2**32
    if codigo != 0 or not os.path.exists(saida):
        print(f'ERRO: Orca saiu com código {codigo}: {ERROS_CLI.get(codigo, "veja a saída abaixo")}')
        print((r.stdout + r.stderr)[-2000:])
        return 1
    if a.pausa:
        inserir_pausas(saida, a.pausa)
    listas = corrigir_diferencas(saida, perfis, proc, fil)
    print(os.path.basename(saida))
    for t, x in zip(('processo', 'filamento', 'impressora'), (listas[0], listas[1], listas[-1])):
        print(f'  alterado em relação ao sistema ({t}): {", ".join(x) or "nada"}')
    res = resumo(saida)
    for k, v in res.items():
        print(f'  {k}: {v}')
    if 'pecas_fatiadas' in res and res['pecas_fatiadas'] < len(a.stls):
        print(f'AVISO: só {res["pecas_fatiadas"]} de {len(a.stls)} peças couberam na mesa; divida em mais mesas.')
        return 2
    if a.abrir:
        abrir_no_orca(saida)
    return 0


def abrir_no_orca(caminho_3mf):
    """Abre o .3mf na interface (janela própria, não espera fechar). Não imprime nada."""
    flags = getattr(subprocess, 'DETACHED_PROCESS', 0) | getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0)
    subprocess.Popen([os.path.join(pasta_orca(), 'orca-slicer.exe'), caminho_3mf], creationflags=flags, close_fds=True)
    print(f'  aberto no OrcaSlicer: {caminho_3mf}')


if __name__ == '__main__':
    sys.exit(main())
