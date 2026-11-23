"""Gera os projetos do Orca do sump pendurado só com perfis de sistema + ajustes.

Rodar: python exemplos/sump-pendurado/gerar_mesas.py
Requer OrcaSlicer instalado (perfis da Creality Ender-3 V3 KE).
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'scripts'))
import orca_projeto  # noqa: E402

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
             'filament_max_volumetric_speed=28']
MESAS = [
    # menor número de mesas: o sump precisa de suporte (o gabarito não tem balanço, então não ganha suporte)
    ('Mesa1_Sump_Gabarito.3mf', True, ['M1_Sump.stl', 'M4_Gabarito_Colagem_A.stl', 'M4_Gabarito_Colagem_B.stl']),
    ('Mesa2_Demais_Pecas.3mf', False, ['M2_Tampa_Sump_virada.stl', 'M2_Capa_Bomba_virada.stl', 'M2_Cesto_Midia.stl',
                                       'M3_Bomba_Base_Voluta.stl', 'M3_Bomba_Torre.stl', 'M3_Bomba_Rotor.stl',
                                       'M3_Adaptador_Motor.stl', 'M5_Tubo_Succao_deitado.stl', 'M5_Molde_Disco_Borracha.stl']),
    # só o filtro precisa de ironing (sede da válvula lisa); na Mesa2 o ironing custaria ~2h a mais
    ('Mesa3_Filtro_Valvula.3mf', False, ['M5_Filtro_Succao.stl']),
]
MAIS_LEVE = {'Mesa3_Filtro_Valvula.3mf': ['ironing_type=top']}
FILAMENTO += ['filament_retraction_length=0.8', 'filament_retraction_speed=40', 'filament_wipe=1']  # menos teia no PETG

os.makedirs(os.path.join(AQUI, '3mf'), exist_ok=True)
falhas = 0
for nome, suporte, stls in MESAS:
    proc = PROCESSO + MAIS_LEVE.get(nome, [])
    args = BASE + sum((['--ajuste', x] for x in proc), []) + sum((['--ajuste-filamento', x] for x in FILAMENTO), [])
    args += ['--nome-processo', 'Sump Pendurado PETG' + (' + suporte' if suporte else '') + (' + ironing' if nome in MAIS_LEVE else '')]
    args += ['--suporte'] * suporte + ['--saida', os.path.join(AQUI, '3mf', nome)]
    args += [os.path.join(AQUI, 'stl', s) for s in stls]
    falhas += orca_projeto.main(args)
sys.exit(falhas)
