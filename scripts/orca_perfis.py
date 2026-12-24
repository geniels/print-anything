"""Leitura e "achatamento" de perfis do OrcaSlicer (impressora, processo, filamento).

Por que existe: a linha de comando do Orca precisa de perfis completos, e um perfil
de usuário só guarda o que difere do perfil de sistema ("inherits"). Resolver a
herança tem duas armadilhas que este módulo evita:

1. Nomes de base se repetem entre marcas (fdm_filament_pet existe em ~30 pastas).
   A herança é resolvida dentro da pasta da marca do perfil de sistema.
2. O .3mf gerado pela linha de comando sai com 'different_settings_to_system'
   vazio; a interface então remonta o perfil de fábrica e perde os ajustes.
   `diferencas_do_sistema` calcula essa lista.
"""
import json
import os

TIPOS = ('machine', 'process', 'filament')
BIBLIOTECA_GENERICA = 'OrcaFilamentLibrary'
# Chaves de identificação, não de configuração: nunca entram na lista de diferenças.
NAO_COMPARAR = {
    'name', 'inherits', 'from', 'instantiation', 'type', 'setting_id', 'filament_id', 'version',
    'compatible_printers', 'compatible_printers_condition', 'compatible_prints',
    'compatible_prints_condition', 'print_settings_id', 'filament_settings_id',
    'printer_settings_id', 'renamed_from', 'is_custom_defined', 'description', 'curr_bed_type',
    'filament_extruder_variant', 'print_extruder_variant', 'print_extruder_id',
}


def ler_json(caminho):
    with open(caminho, encoding='utf-8') as f:
        return json.load(f)


def pasta_orca():
    return os.environ.get('ORCA_DIR', r'C:\Program Files\OrcaSlicer')


def pasta_usuario_orca():
    """Pasta dos perfis de usuário (%APPDATA%/OrcaSlicer/user/<id>), ou None."""
    base = os.path.join(os.environ.get('APPDATA', ''), 'OrcaSlicer', 'user')
    if not os.path.isdir(base):
        return None
    for nome in sorted(os.listdir(base)):
        p = os.path.join(base, nome)
        if os.path.isdir(os.path.join(p, 'machine')) or os.path.isdir(os.path.join(p, 'process')):
            return p
    return None


class Perfis:
    def __init__(self, pasta_perfis=None, pasta_usuario=None):
        self.pasta_perfis = pasta_perfis or os.path.join(pasta_orca(), 'resources', 'profiles')
        self.pasta_usuario = pasta_usuario
        # Índice só de nomes de arquivo (rápido): (marca, tipo, nome) -> caminho.
        # Nos perfis do Orca o nome do arquivo é o nome do perfil + .json.
        self._sistema = {}
        for marca in sorted(os.listdir(self.pasta_perfis)):
            pm = os.path.join(self.pasta_perfis, marca)
            if not os.path.isdir(pm):
                continue
            for tipo in TIPOS:
                for raiz, _, arquivos in os.walk(os.path.join(pm, tipo)):
                    for a in arquivos:
                        if a.endswith('.json'):
                            self._sistema.setdefault((marca, tipo, a[:-5]), os.path.join(raiz, a))
        self._usuario = {}
        if pasta_usuario:
            for tipo in TIPOS:
                pt = os.path.join(pasta_usuario, tipo)
                if os.path.isdir(pt):
                    for a in os.listdir(pt):
                        if a.endswith('.json'):
                            self._usuario[(tipo, a[:-5])] = os.path.join(pt, a)

    def marcas_com(self, tipo, nome):
        return [m for (m, t, n) in self._sistema if t == tipo and n == nome]

    def _marca_de(self, tipo, nome, preferida=None):
        marcas = self.marcas_com(tipo, nome)
        if not marcas:
            raise KeyError(f'perfil de sistema não encontrado: {tipo} "{nome}"')
        if preferida in marcas:
            return preferida
        especificas = [m for m in marcas if m != BIBLIOTECA_GENERICA]
        return (especificas or marcas)[0]

    def sistema(self, tipo, nome, marca=None):
        m = self._marca_de(tipo, nome, marca)
        return ler_json(self._sistema[(m, tipo, nome)]), m

    def achar(self, tipo, nome):
        """Perfil pelo nome: primeiro os de usuário, depois os de sistema. Retorna (dados, é_usuario)."""
        if (tipo, nome) in self._usuario:
            return ler_json(self._usuario[(tipo, nome)]), True
        return self.sistema(tipo, nome)[0], False

    def achatar(self, dados, tipo):
        """Mescla a cadeia de herança (pai primeiro). A marca é fixada pelo primeiro pai de sistema."""
        cadeia, marca = [dados], None
        while cadeia[-1].get('inherits'):
            pai, marca = self.sistema(tipo, cadeia[-1]['inherits'], marca)
            cadeia.append(pai)
        final = {}
        for c in reversed(cadeia):
            final.update(c)
        return final

    def sistema_achatado(self, tipo, nome):
        return self.achatar(self.sistema(tipo, nome)[0], tipo)


def _normal(v):
    return [str(x) for x in v] if isinstance(v, list) else [str(v)]


def diferencas_do_sistema(projeto, sistema_achatado, pedidas=()):
    """Chaves cujo valor no projeto difere do perfil de sistema (formato do .3mf).

    `pedidas`: chaves do perfil usado. As que o sistema não menciona (valem o padrão do Orca) entram sempre;
    sem isso, a interface as devolveria ao padrão.
    """
    return sorted(k for k in set(sistema_achatado) | set(pedidas)
                  if k not in NAO_COMPARAR and k in projeto
                  and (k not in sistema_achatado or _normal(projeto[k]) != _normal(sistema_achatado[k])))
