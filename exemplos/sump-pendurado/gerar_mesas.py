"""Gera os projetos do Orca do sump pendurado só com perfis de sistema + ajustes.

Rodar: python exemplos/sump-pendurado/gerar_mesas.py
Requer OrcaSlicer instalado (perfis da Creality Ender-3 V3 KE).
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'scripts'))
import orca_projeto  # noqa: E402
import math, re, zipfile  # noqa: E402

VAZAO_MAX = 12.5   # mm³/s; R7 do REQUISITOS.md


def vazao_maxima(arq_3mf):
    """Maior vazão (mm³/s) nas extrusões > 2 mm do gcode já fatiado dentro do .3mf."""
    x = y = f = maior = 0.0
    with zipfile.ZipFile(arq_3mf) as z:
        for linha in z.read('Metadata/plate_1.gcode').decode().splitlines():
            if not linha.startswith('G1'):
                continue
            m = dict((k, float(v)) for k, v in re.findall(r'([XYEF])(-?[\d.]+)', linha))
            f = m.get('F', f)
            nx, ny = m.get('X', x), m.get('Y', y)
            d = math.hypot(nx - x, ny - y)
            if m.get('E', 0) > 0 and d > 2:
                maior = max(maior, m['E'] * math.pi * 0.875 ** 2 / d * f / 60)   # filamento de 1,75 mm
            x, y = nx, ny
    return maior

BASE = [
    '--impressora', 'Creality Ender-3 V3 KE 0.4 nozzle',
    '--filamento', 'Creality Generic PETG @Ender-3V3-all',
    '--processo', '0.20mm Standard @Creality Ender3V3KE',
    '--mesa', 'High Temp Plate',
]
# PETG sem empenar, peça que vai ficar na água: 4 paredes para vedar e segurar rosca de parafuso
PROCESSO = ['wall_loops=4', 'sparse_infill_density=25%', 'sparse_infill_pattern=gyroid',
            'top_shell_layers=5', 'bottom_shell_layers=5', 'initial_layer_speed=35',
            'outer_wall_speed=100', 'inner_wall_speed=150', 'sparse_infill_speed=180',
            'elefant_foot_compensation=0.15', 'brim_type=outer_only', 'brim_width=5']
FILAMENTO = ['nozzle_temperature=235', 'nozzle_temperature_initial_layer=240',
             'nozzle_temperature_range_low=235', 'nozzle_temperature_range_high=240',
             'hot_plate_temp=78', 'hot_plate_temp_initial_layer=78',
             'textured_plate_temp=78', 'textured_plate_temp_initial_layer=78',
             'fan_min_speed=50', 'fan_max_speed=50', 'close_fan_the_first_x_layers=3',
             'filament_max_volumetric_speed=12']  # 28 (perfil Creality) deixou parede porosa no PETG
MESAS = [
    # o sump fica sozinho: só ele precisa de suporte
    ('Mesa1_Sump.3mf', True, ['M1_Sump.stl']),
    ('Mesa2_Demais_Pecas.3mf', False, ['M2_Tampa_Sump_virada.stl', 'M2_Capa_Bomba_virada.stl', 'M2_Cesto_Midia.stl',
                                       'M2_Tubo_Airlift_deitado.stl', 'M2_Filtro_Airlift.stl']),
    # variante para aquário de 40 cm de altura: no lugar do tubo e do filtro da Mesa2
    ('Extra_Airlift_Aquario_40cm.3mf', False, ['A40_Tubo_Cima_deitado.stl', 'A40_Extensao_deitada.stl', 'A40_Filtro.stl']),
    # bomba com acoplamento magnético (no lugar do tubo do airlift; o filtro é o mesmo da Mesa2)
    ('Mesa3_Bomba_Magnetica.3mf', False, ['M3_Tubo_Succao_deitado.stl', 'M3_Base.stl', 'M3_Rotor_pausa_Z5.stl', 'M3_Tampa.stl',
                                          'M3_Disco_Motor_virado.stl', 'M3_Suporte_Motor.stl', 'M3_Calco_1mm.stl',
                                          'M3_Calco_1mm.stl', 'M3_Calco_2mm.stl', 'M3_Gabarito_Pino.stl', 'M3_Bucha_furo_27.stl', 'M3_Bucha_furo_28.stl',
                                          'M3_Bucha_furo_29.stl', 'M3_Bucha_furo_30.stl', 'M3_Bucha_furo_31.stl']),
    # acople por mangueira: motor em cima no adaptador antigo, sem ímãs (usa base, rotor, tampa e tubo da Mesa3)
    ('Extra_Acople_Mangueira.3mf', False, ['M3_Torre_Motor.stl', 'M3_Luva_Motor.stl', 'M3_Luva_Eixo.stl']),
]
PAUSAS = {'Mesa3_Bomba_Magnetica.3mf': ['5']}   # pôr os ímãs no rotor antes da camada que fecha os bolsos
MAIS_LEVE = {}
FILAMENTO += ['filament_retraction_length=0.8', 'filament_retraction_speed=40', 'filament_wipe=1']  # menos teia no PETG

os.makedirs(os.path.join(AQUI, '3mf'), exist_ok=True)
falhas = 0
for nome, suporte, stls in MESAS:
    proc = PROCESSO + MAIS_LEVE.get(nome, [])
    args = BASE + sum((['--ajuste', x] for x in proc), []) + sum((['--ajuste-filamento', x] for x in FILAMENTO), [])
    args += ['--nome-processo', 'Sump Pendurado PETG' + (' + suporte' if suporte else '') + (' + ironing' if nome in MAIS_LEVE else '')]
    args += ['--suporte'] * suporte + ['--saida', os.path.join(AQUI, '3mf', nome)]
    args += sum((['--pausa', z] for z in PAUSAS.get(nome, [])), [])
    args += [os.path.join(AQUI, 'stl', s) for s in stls]
    falhas += orca_projeto.main(args)
    v = vazao_maxima(os.path.join(AQUI, '3mf', nome))
    print(f'{nome}: vazão máxima {v:.1f} mm³/s' + ('' if v <= VAZAO_MAX else f'  FALHA: acima de {VAZAO_MAX}'))
    falhas += v > VAZAO_MAX
sys.exit(falhas)
