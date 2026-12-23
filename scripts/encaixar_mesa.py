"""Encaixa muitas peças soltas no menor número de mesas, pela silhueta (uma letra entra no vão da outra).

Uso: python encaixar_mesa.py --saida pasta_nova pecas/*.stl

Recebe os STLs já na posição de impressão e grava cópias posicionadas (M1_*.stl, M2_*.stl...) e uma previa.png.
Só gira 0 ou 180 graus: as linhas da primeira camada ficam na mesma direção em todas as peças.
Depois, uma mesa por vez: python orca_projeto.py ... --manter-posicao --saida Mesa1.3mf pasta_nova/M1_*.stl

Precisa de: pip install numpy scipy pillow
"""
import argparse
import glob
import math
import os
import random
import struct
import sys
import time

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt
from scipy.signal import fftconvolve

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stl_balancos import ler_stl  # noqa: E402

PX = 2  # pontos por mm


def girar(t):
    """Giro de 180 graus que mantém a peça começando em x = y = 0."""
    t = t.copy()
    t[:, :, :2] = t[:, :, :2].max((0, 1)) - t[:, :, :2]
    return t


def silhueta(t):
    """Máscara da peça vista de cima; t é uma matriz (triângulos, 3 vértices, xyz) que começa em x = y = 0."""
    w, h = (np.ceil(t[:, :, :2].max((0, 1)) * PX).astype(int) + 1).tolist()
    img = Image.new('1', (w, h))
    d = ImageDraw.Draw(img)
    for tri in t[:, :, :2] * PX:
        d.polygon([tuple(p) for p in tri.tolist()], fill=1)
    return np.asarray(img).astype(np.float32)


def encaixar(mascaras, ordem, largura, altura, folga):
    """mascaras[peça] = (normal, girada). Põe as peças na ordem dada, abrindo mesa quando não cabe. Devolve ({peça: (mesa, girada, x, y)} em pontos, mesas)."""
    raio = folga * PX + 1  # +1: arredondamento das duas silhuetas
    mesas, proibido, pos = [], [], {}
    for i in ordem:
        for m in range(len(mesas) + 1):
            if m == len(mesas):
                mesas.append(np.zeros((altura, largura), np.float32))
                proibido.append(np.zeros((altura, largura), np.float32))
            melhor = None
            for girada, a in enumerate(mascaras[i]):
                livre = fftconvolve(proibido[m], a[::-1, ::-1], mode='valid') < 0.5
                if livre.any():
                    y, x = np.where(livre)
                    nota = y + 0.35 * x
                    k = nota.argmin()
                    if melhor is None or nota[k] < melhor[0]:
                        melhor = (nota[k], girada, int(x[k]), int(y[k]), a)
            if melhor:
                _, girada, x, y, a = melhor
                h, w = a.shape
                mesas[m][y:y + h, x:x + w] = np.maximum(mesas[m][y:y + h, x:x + w], a)
                proibido[m] = (distance_transform_edt(mesas[m] < 0.5) <= raio).astype(np.float32)
                pos[i] = (m, girada, x, y)
                break
    return pos, mesas


def procurar(mascaras, largura, altura, folga, tempo):
    """Tenta ordens diferentes até o tempo acabar; menos mesas ganha, depois a última mesa mais vazia."""
    sorteio = random.Random(0)  # mesma entrada, mesmas tentativas
    minimo = math.ceil(sum(m[0].sum() for m in mascaras) / (largura * altura))
    fim, melhor, variacao = time.time() + tempo, None, 0
    while melhor is None or (len(melhor[1]) > minimo and time.time() < fim):
        ordem = sorted(range(len(mascaras)), key=lambda i: -mascaras[i][0].size * sorteio.uniform(1 - variacao, 1 + variacao))
        pos, mesas = encaixar(mascaras, ordem, largura, altura, folga)
        if melhor is None or (len(mesas), mesas[-1].sum()) < (len(melhor[1]), melhor[1][-1].sum()):
            melhor = pos, mesas
        variacao = 0.3
    return melhor


def gravar_stl(caminho, t):
    with open(caminho, 'wb') as f:
        f.write(b'\0' * 80 + struct.pack('<I', len(t)))
        for tri in t.reshape(-1, 9).tolist():
            f.write(struct.pack('<12fH', 0, 0, 0, *tri, 0))


def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--saida', required=True, help='pasta dos STLs posicionados')
    ap.add_argument('--cama', type=float, nargs=2, default=(220, 220), metavar=('X', 'Y'), help='mm (padrão 220 220)')
    ap.add_argument('--margem', type=float, default=5, help='mm livres em volta da cama (padrão 5)')
    ap.add_argument('--folga', type=float, default=3, help='mm entre peças (padrão 3)')
    ap.add_argument('--tempo', type=float, default=30, help='segundos procurando um encaixe com menos mesas (padrão 30)')
    ap.add_argument('stls', nargs='+')
    a = ap.parse_args(argv)
    arqs = sorted(f for s in a.stls for f in (glob.glob(s) or [s]))
    nomes = [os.path.basename(f) for f in arqs]
    if len(set(nomes)) < len(nomes):
        raise SystemExit('ERRO: há peças com o mesmo nome de arquivo')
    if glob.glob(os.path.join(glob.escape(a.saida), 'M*_*.stl')):
        raise SystemExit(f'ERRO: {a.saida} já tem mesas gravadas; use uma pasta nova para não misturar')

    pecas = []
    for f in arqs:
        t = np.array(ler_stl(f), float)
        pecas.append(t - t.min((0, 1)))
    mascaras = [(silhueta(t), silhueta(girar(t))) for t in pecas]
    largura, altura = (int((c - 2 * a.margem) * PX) for c in a.cama)
    grandes = [n for n, (m, _) in zip(nomes, mascaras) if m.shape[0] > altura or m.shape[1] > largura]
    if grandes:
        raise SystemExit(f'ERRO: não cabe na cama com a margem de {a.margem:g} mm: {", ".join(grandes)}')

    pos, mesas = procurar(mascaras, largura, altura, a.folga, a.tempo)
    os.makedirs(a.saida, exist_ok=True)
    centro = []
    for mesa in mesas:  # centraliza o conjunto na cama
        y, x = np.where(mesa > 0)
        centro.append([c / 2 - (v.min() + v.max()) / 2 / PX for c, v in zip(a.cama, (x, y))])
    for i, (m, girada, x, y) in pos.items():
        t = girar(pecas[i]) if girada else pecas[i]
        t = t + [x / PX + centro[m][0], y / PX + centro[m][1], 0]
        gravar_stl(os.path.join(a.saida, f'M{m + 1}_{nomes[i]}'), t)
    borda = np.ones((altura, 4), np.float32)
    faixa = np.hstack([q for mesa in mesas for q in (1 - mesa[::-1], borda * 0.5)])
    Image.fromarray((faixa * 255).astype(np.uint8)).save(os.path.join(a.saida, 'previa.png'))
    for m, mesa in enumerate(mesas):
        n = sum(p[0] == m for p in pos.values())
        print(f'Mesa {m + 1}: {n} peças, {mesa.mean():.0%} da área útil')
    return 0


if __name__ == '__main__':
    sys.exit(main())
