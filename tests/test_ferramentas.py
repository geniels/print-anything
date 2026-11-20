"""Testes dos scripts que rodam fora do Fusion. Rodar: python -m unittest discover tests"""
import json
import os
import struct
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from orca_perfis import Perfis, diferencas_do_sistema  # noqa: E402
from stl_balancos import balancos, ler_stl  # noqa: E402


def caixa_tris(x0, y0, z0, x1, y1, z1):
    p = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    faces = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]  # normais para fora
    return [t for a, b, c, d in faces for t in ((p[a], p[b], p[c]), (p[a], p[c], p[d]))]


def gravar_stl(caminho, tris):
    with open(caminho, 'wb') as f:
        f.write(b'\0' * 80 + struct.pack('<I', len(tris)))
        for t in tris:
            f.write(struct.pack('<12fH', 0, 0, 0, *t[0], *t[1], *t[2], 0))


class TesteBalancos(unittest.TestCase):
    def test_t_invertido(self):
        # haste 10x10 de 0 a 20, travessa 30x10 de 20 a 25: a travessa tem 2 abas de 10x10 no ar em Z=20
        tris = caixa_tris(10, 0, 0, 20, 10, 20) + caixa_tris(0, 0, 20, 30, 10, 25)
        with tempfile.TemporaryDirectory() as d:
            arq = os.path.join(d, 't.stl')
            gravar_stl(arq, tris)
            g = balancos(ler_stl(arq))
        # a face de baixo inteira da travessa (30x10) aparece; a parte sobre a haste é coincidente
        self.assertAlmostEqual(g[(20.0, 'plana')], 300.0, places=3)
        self.assertNotIn((0.0, 'plana'), g)  # o fundo encostado na mesa não conta


class TestePerfis(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        r = self.tmp.name

        def gravar(*partes, **dados):
            caminho = os.path.join(r, *partes)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            with open(caminho, 'w', encoding='utf-8') as f:
                json.dump(dados, f)
        # a mesma base existe em duas marcas com valores diferentes: só a da marca certa vale
        gravar('perfis', 'Outra', 'filament', 'fdm_filament_common.json', name='fdm_filament_common', type='filament', filament_type=['PET'], hot_plate_temp=['60'])
        gravar('perfis', 'Creality', 'filament', 'fdm_filament_common.json', name='fdm_filament_common', type='filament', filament_type=['PETG'], hot_plate_temp=['70'])
        gravar('perfis', 'Creality', 'filament', 'Creality PETG.json', name='Creality PETG', type='filament', inherits='fdm_filament_common', nozzle_temperature=['250'])
        gravar('usuario', 'filament', 'Meu PETG.json', name='Meu PETG', type='filament', inherits='Creality PETG', nozzle_temperature=['235'], **{'from': 'User'})
        self.p = Perfis(os.path.join(r, 'perfis'), os.path.join(r, 'usuario'))

    def tearDown(self):
        self.tmp.cleanup()

    def test_heranca_na_marca_certa(self):
        dados, usuario = self.p.achar('filament', 'Meu PETG')
        self.assertTrue(usuario)
        f = self.p.achatar(dados, 'filament')
        self.assertEqual(f['filament_type'], ['PETG'])
        self.assertEqual(f['hot_plate_temp'], ['70'])
        self.assertEqual(f['nozzle_temperature'], ['235'])

    def test_diferencas(self):
        f = self.p.achatar(self.p.achar('filament', 'Meu PETG')[0], 'filament')
        f['hot_plate_temp'] = ['78']
        self.assertEqual(diferencas_do_sistema(f, self.p.sistema_achatado('filament', 'Creality PETG')),
                         ['hot_plate_temp', 'nozzle_temperature'])


if __name__ == '__main__':
    unittest.main()
