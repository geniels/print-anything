"""Gera o projeto do Orca da case (base + tampa na mesma mesa) só com perfis de sistema + ajustes.

Rodar: python exemplos/case-carregador/gerar_mesa.py
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', 'scripts'))
import orca_projeto  # noqa: E402

# Peça pequena, sem água nem carga: 3 paredes e 20% bastam. Pé de elefante importa no lábio da tampa.
PROCESSO = ['wall_loops=3', 'sparse_infill_density=20%', 'sparse_infill_pattern=gyroid',
            'top_shell_layers=5', 'bottom_shell_layers=5', 'initial_layer_speed=35',
            'outer_wall_speed=100', 'inner_wall_speed=150', 'sparse_infill_speed=180',
            'elefant_foot_compensation=0.15', 'brim_type=outer_only', 'brim_width=5']
FILAMENTO = ['nozzle_temperature=235', 'nozzle_temperature_initial_layer=240',
             'nozzle_temperature_range_low=235', 'nozzle_temperature_range_high=240',
             'hot_plate_temp=78', 'hot_plate_temp_initial_layer=78',
             'textured_plate_temp=78', 'textured_plate_temp_initial_layer=78',
             'fan_min_speed=50', 'fan_max_speed=50', 'close_fan_the_first_x_layers=3',
             'filament_max_volumetric_speed=28']

args = ['--impressora', 'Creality Ender-3 V3 KE 0.4 nozzle',
        '--filamento', 'Creality Generic PETG @Ender-3V3-all',
        '--processo', '0.20mm Standard @Creality Ender3V3KE',
        '--mesa', 'High Temp Plate', '--nome-processo', 'Case Carregador PETG']
args += sum((['--ajuste', x] for x in PROCESSO), []) + sum((['--ajuste-filamento', x] for x in FILAMENTO), [])
args += ['--saida', os.path.join(AQUI, '3mf', 'Mesa1_Case.3mf')]
args += [os.path.join(AQUI, 'stl', s) for s in ('M1_Case_Base.stl', 'M1_Case_Tampa_virada.stl')]
sys.exit(orca_projeto.main(args))
