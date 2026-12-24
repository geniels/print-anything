"""Testes dos scripts que rodam fora do Fusion. Rodar: python -m unittest discover tests"""
import json
import os
import shutil
import struct
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from orca_perfis import Perfis, diferencas_do_sistema  # noqa: E402
from stl_balancos import balancos, ler_stl  # noqa: E402
try:
    import comparar_fontes
    import encaixar_mesa
except ModuleNotFoundError:  # numpy, scipy e pillow são opcionais
    comparar_fontes = encaixar_mesa = None
FONTES_WINDOWS = r'C:\Windows\Fonts'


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

    def test_ajuste_que_o_perfil_de_sistema_nao_menciona(self):
        sistema = self.p.sistema_achatado('filament', 'Creality PETG')
        projeto = dict(sistema, filament_z_hop=['0.4'], chave_do_orca=['1'])
        self.assertEqual(diferencas_do_sistema(projeto, sistema, {'filament_z_hop', 'name', 'fora_do_projeto'}),
                         ['filament_z_hop'])


@unittest.skipUnless(encaixar_mesa, 'precisa de numpy, scipy e pillow')
class TesteEncaixe(unittest.TestCase):
    def encaixar(self, pecas, cama):
        with tempfile.TemporaryDirectory() as d:
            for i, tris in enumerate(pecas):
                gravar_stl(os.path.join(d, f'p{i}.stl'), tris)
            saida = os.path.join(d, 'saida')
            encaixar_mesa.main(['--saida', saida, '--cama', str(cama), str(cama), '--tempo', '1', os.path.join(d, '*.stl')])
            r = {}
            for nome in sorted(os.listdir(saida)):
                if nome.endswith('.stl'):
                    p = [v for t in ler_stl(os.path.join(saida, nome)) for v in t]
                    r[nome] = [f(v[i] for v in p) for f in (min, max) for i in (0, 1)]
            return r

    def test_folga_margem_e_segunda_mesa(self):
        r = self.encaixar([caixa_tris(7, 7, 2, 47, 47, 10)] * 5, 100)  # cabem 4 por mesa
        self.assertEqual([n[:2] for n in r], ['M1'] * 4 + ['M2'])
        caixas = list(r.values())[:4]
        for i, a in enumerate(caixas):
            self.assertTrue(min(a) >= 5 and max(a) <= 95, a)
            for b in caixas[:i]:
                self.assertGreaterEqual(max(a[0] - b[2], b[0] - a[2], a[1] - b[3], b[1] - a[3]), 3)

    def test_peca_dentro_do_vao_da_outra(self):
        moldura = (caixa_tris(0, 0, 0, 90, 10, 5) + caixa_tris(0, 80, 0, 90, 90, 5)
                   + caixa_tris(0, 0, 0, 10, 90, 5) + caixa_tris(80, 0, 0, 90, 90, 5))
        r = self.encaixar([moldura, caixa_tris(0, 0, 0, 50, 50, 5)], 102)
        self.assertEqual([n[:2] for n in r], ['M1', 'M1'])


@unittest.skipUnless(comparar_fontes and os.path.exists(os.path.join(FONTES_WINDOWS, 'times.ttf')),
                     'precisa de numpy, scipy, pillow e das fontes do Windows')
class TesteFontes(unittest.TestCase):
    def test_acha_a_fonte_da_foto(self):
        from PIL import Image, ImageDraw, ImageFont
        linhas, corpo, pontos = [['bola de', 400], ['lado', 400]], 40, []
        with tempfile.TemporaryDirectory() as d:
            for f in ('arial.ttf', 'times.ttf'):
                shutil.copy(os.path.join(FONTES_WINDOWS, f), d)
            img = Image.new('RGB', (1520, 1040), (20, 40, 120))  # 8x maior e depois reduzida, como numa foto
            fonte = ImageFont.truetype(os.path.join(d, 'times.ttf'), corpo * 8)
            regua = ImageFont.truetype(os.path.join(d, 'times.ttf'), comparar_fontes.REGUA)
            for li, (texto, _) in enumerate(linhas):
                x, y = 20, 50 + 50 * li
                for i, c in enumerate(texto):
                    ImageDraw.Draw(img).text((x * 8, y * 8), c, font=fonte, fill='white', anchor='ls')
                    if c in 'bld':
                        esq, topo, _ = comparar_fontes.tinta(regua, c)
                        alto = i % 2 == 0
                        pontos.append([li, i, 'esq', x + esq * corpo, 'topo' if alto else 'base', y + topo * corpo * alto])
                    x += regua.getlength(c) * corpo / comparar_fontes.REGUA
            img.resize((190, 130), Image.LANCZOS).save(os.path.join(d, 'foto.png'))
            foto = comparar_fontes.Foto({'foto': 'foto.png', 'recorte': [0, 0, 190, 130], 'linhas': linhas, 'pontos': pontos}, d)
            nota = {n: comparar_fontes.ajustar(foto, a)[:2] for n, a in comparar_fontes.familias(d).items()}
        self.assertGreater(nota['times'][0], 0.9)
        self.assertGreater(nota['times'][0], nota['arial'][0] + 0.05)
        self.assertAlmostEqual(nota['times'][1][0], 50 / corpo, delta=0.03)  # entrelinha


if __name__ == '__main__':
    unittest.main()
