"""Descobre qual fonte está numa foto: renderiza cada candidata com a perspectiva da foto e compara pixel a pixel.

Uso: python comparar_fontes.py medidas.json pasta_com_fontes [--previa comparacao.png]

Nota de 0 a 1 (maior = mais parecida). Só vale para comparar candidatas entre si, e diferença até 0,02 é empate: aí a
foto não decide, confirme no olho com a prévia ou com o arquivo original da arte. Leva de 10 a 30 s por fonte.
Também mostra a entrelinha e o espaço entre letras de cada ajuste, em relação ao corpo da fonte (em).

medidas.json (x e y em pixels da foto inteira):
{
  "foto": "parede.jpg",                      caminho relativo a este arquivo
  "recorte": [959, 135, 1169, 300],          x0, y0, x1, y1 em volta do texto, com um pouco de sobra
  "ignorar": [[1136, 230, 1169, 300]],       opcional: retângulos com algo na frente do texto
  "letras_escuras": false,                   opcional: true se o texto é mais escuro que o fundo
  "linhas": [["velocidade e", 700], ["de verdade!", 300]],     texto e peso (400 normal, 700 negrito)
  "pontos": [[0, 2, "esq", 1011.3, "base", 179.3], ...]
}
Cada ponto: linha, letra (as duas contam do 0; espaço conta), lado da letra (esq/dir) e seu x, altura (topo/base) e seu y.
Marque 3 ou mais por linha, espalhados do começo ao fim, em letras de lado reto (l, d, b, i). Sem altura: null, null.

Fontes: .ttf/.otf com o nome do Google Fonts (Familia-Bold.ttf, Familia[wght].ttf); usa o peso mais próximo.
Precisa de: pip install numpy scipy pillow
"""
import argparse
import glob
import json
import os
import re
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import least_squares

EM = 100  # tamanho em que as letras são desenhadas
EMPATE = 0.02  # mudar só o passo do ajuste já moveu a nota em 0,012
REGUA = 1000  # tamanho em que são medidas: em corpo pequeno a medida vem arredondada para pixel inteiro
PESOS = {'thin': 100, 'extralight': 200, 'light': 300, 'regular': 400, 'medium': 500, 'semibold': 600, 'bold': 700,
         'extrabold': 800, 'black': 900}


def familias(pasta):
    """{família: {peso: arquivo}}; fonte variável entra com peso None. Itálicas ficam de fora."""
    r = {}
    for f in sorted(glob.glob(os.path.join(glob.escape(pasta), '*.[to]tf'))):
        nome = os.path.splitext(os.path.basename(f))[0]
        if 'italic' in nome.lower():
            continue
        familia, estilo = re.match(r'([^\[-]+)-?([^\[]*)', nome).groups()
        r.setdefault(familia, {})[None if '[' in nome else PESOS.get(estilo.lower(), 400)] = f
    return r


def abrir(arquivos, peso, corpo=EM):
    if None not in arquivos:
        return ImageFont.truetype(arquivos[min(arquivos, key=lambda p: abs(p - peso))], corpo)
    fonte = ImageFont.truetype(arquivos[None], corpo)
    eixos = fonte.get_variation_axes()
    fonte.set_variation_by_axes([min(max(peso, e['minimum']), e['maximum']) if e['name'] in (b'Weight', 'Weight')
                                 else e['default'] for e in eixos])
    return fonte


def tinta(regua, letra):
    """(esquerda, topo, direita) da letra em em. O getbbox do Pillow não serve: inclui o avanço, não só o desenho."""
    mascara, (dx, dy) = regua.getmask2(letra, 'L', anchor='ls')
    x0, y0, x1, _ = mascara.getbbox()
    return (x0 + dx) / REGUA, (y0 + dy) / REGUA, (x1 + dx) / REGUA


class Foto:
    def __init__(self, medidas, base='.'):
        x0, y0, x1, y1 = medidas['recorte']
        img = np.asarray(Image.open(os.path.join(base, medidas['foto'])).convert('RGB').crop((x0, y0, x1, y1))).astype(float)
        canal = img.reshape(-1, 3).std(0).argmax()  # o de maior contraste entre letra e fundo
        self.img = img[:, :, canal] * (-1 if medidas.get('letras_escuras') else 1)
        self.origem = x0, y0
        self.vale = np.ones(self.img.shape, bool)
        for a, b, c, d in medidas.get('ignorar', []):
            self.vale[max(b - y0, 0):max(d - y0, 0), max(a - x0, 0):max(c - x0, 0)] = False
        self.linhas = medidas['linhas']
        self.pesos = sorted({p for _, p in self.linhas}, reverse=True)
        self.pontos = medidas['pontos']


def ajustar(foto, arquivos):
    """Ajusta perspectiva, entrelinha e espaço entre letras. Devolve (nota, entrelinhas, espaços por peso, imagem)."""
    fontes = [abrir(arquivos, p) for _, p in foto.linhas]
    reguas = [abrir(arquivos, p, REGUA) for _, p in foto.linhas]
    avancos = [[r.getlength(c) / REGUA for c in t] for r, (t, _) in zip(reguas, foto.linhas)]
    estilo = [foto.pesos.index(p) for _, p in foto.linhas]
    nl, ne = len(foto.linhas), len(foto.pesos)

    # 1) pontos marcados: posição de cada um na fonte (em) e na foto (px do recorte)
    alvo = []
    for li, i, lado, x, altura, y in foto.pontos:
        esq, topo, dir_ = tinta(reguas[li], foto.linhas[li][0][i])
        X = sum(avancos[li][:i]) + (esq if lado == 'esq' else dir_)
        alvo.append((X, topo if altura == 'topo' else 0, li, i, x - foto.origem[0],
                     0 if y is None else y - foto.origem[1], y is not None))
    X, Y, li, i, px, py, tem_y = (np.array(c, float) for c in zip(*alvo))
    li, tem_y = li.astype(int), tem_y.astype(bool)
    A = np.c_[X, Y + 1.2 * li, np.ones(len(X))]
    ax, ay = np.linalg.lstsq(A, px, rcond=None)[0], np.linalg.lstsq(A[tem_y], py[tem_y], rcond=None)[0]
    corpo = float(np.hypot(ax[1], ay[1]))  # px da foto por em
    # q = perspectiva (8) + linha de base das linhas 2.. + espaço entre letras por peso + desfoque + brilho dos pesos 2..
    q0 = np.r_[ax / corpo, ay / corpo, 0, 0, 1.2 * np.arange(1, nl), np.zeros(ne)]
    base = lambda q: np.r_[0, q[8:7 + nl]]  # noqa: E731
    espaco = lambda q: q[7 + nl:7 + nl + ne]  # noqa: E731

    def erro_pontos(q):
        u, v = X + i * espaco(q)[np.array(estilo)[li]], Y + base(q)[li]
        w = q[6] * u + q[7] * v + 1
        return np.r_[(q[0] * u + q[1] * v + q[2]) / w - px / corpo,
                     ((q[3] * u + q[4] * v + q[5]) / w - py / corpo) * tem_y, espaco(q)]
    q0 = least_squares(erro_pontos, q0, max_nfev=200).x

    # 2) pixels: desenha a frase inteira na perspectiva da foto
    yy, xx = np.mgrid[:foto.img.shape[0], :foto.img.shape[1]] / corpo
    sem_fundo = lambda m: m - gaussian_filter(m, 0.4 * corpo)  # tira sombra e luz desigual  # noqa: E731

    def desenhar(q):
        M = np.linalg.inv(np.array([q[:3], q[3:6], [q[6], q[7], 1]]))
        w = M[2, 0] * xx + M[2, 1] * yy + M[2, 2]
        u, v = (M[0, 0] * xx + M[0, 1] * yy + M[0, 2]) / w, (M[1, 0] * xx + M[1, 1] * yy + M[1, 2]) / w
        out = np.zeros_like(u)
        for (texto, _), f, e, b, av in zip(foto.linhas, fontes, estilo, base(q), avancos):
            passo = espaco(q)[e]
            faixa = Image.new('L', (int((sum(av) + max(passo, 0) * len(texto) + 1) * EM), 2 * EM))
            d, x = ImageDraw.Draw(faixa), 0.3
            for c, a in zip(texto, av):
                d.text((x * EM, 1.35 * EM), c, font=f, fill=255, anchor='ls')
                x += a + passo
            borrada = gaussian_filter(np.asarray(faixa) / 255, abs(q[7 + nl + ne]) * EM / corpo)
            out += map_coordinates(borrada, [(v - b) * EM + 1.35 * EM, u * EM + 0.3 * EM], order=1) * np.r_[1, q[8 + nl + ne:]][e]
        return out

    norma = lambda m: (m - m.mean()) / (m.std() + 1e-9)  # noqa: E731
    real = norma(sem_fundo(foto.img)[foto.vale])
    escala = np.r_[.01, .01, .02, .01, .01, .02, .002, .002, [.02] * (nl - 1), [.005] * ne, .2, [.1] * (ne - 1)]
    q0 = np.r_[q0, 1.5, [.8] * (ne - 1)]  # 1,5 px de desfoque para começar
    # z = 10 no começo e passo de 5% dele: 0,5 da escala de cada parâmetro. Passo menor não muda o desenho e o ajuste trava.
    real_q = lambda z: q0 + escala * (z - 10)  # noqa: E731
    r = least_squares(lambda z: norma(sem_fundo(desenhar(real_q(z)))[foto.vale]) - real, np.full(len(q0), 10.0),
                      max_nfev=30, diff_step=0.05)
    q = real_q(r.x)
    return 1 - (r.fun ** 2).mean() / 2, np.diff(base(q)), espaco(q), desenhar(q)


def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('medidas')
    ap.add_argument('fontes', help='pasta com as fontes candidatas')
    ap.add_argument('--previa', help='.png com a foto em cima e as 4 melhores embaixo, na mesma perspectiva')
    a = ap.parse_args(argv)
    with open(a.medidas, encoding='utf-8') as f:
        foto = Foto(json.load(f), os.path.dirname(os.path.abspath(a.medidas)))
    r = []
    for nome, arquivos in familias(a.fontes).items():
        try:
            r.append((*ajustar(foto, arquivos), nome))
            print(f'  {r[-1][0]:.3f} {nome}', flush=True)
        except (OSError, ValueError, np.linalg.LinAlgError) as e:  # fonte quebrada ou sem ajuste não para as outras
            print(f'  falhou {nome}: {e}', flush=True)
    if not r:
        raise SystemExit('ERRO: nenhuma fonte pôde ser comparada')
    r.sort(key=lambda x: -x[0])
    print('\nMelhores (nota, fonte, entrelinhas, espaço entre letras por peso):')
    for nota, entre, espaco, _, nome in r[:10]:
        print(f'  {nota:.3f} {nome}  {np.round(entre, 3).tolist()}  '
              f'{dict(zip(foto.pesos, np.round(espaco, 3).tolist()))}')
    empate = [x[4] for x in r if r[0][0] - x[0] <= EMPATE]
    if len(empate) > 1:
        print(f'EMPATE entre {", ".join(empate)}: a foto não decide.')
    if a.previa:
        cinza = lambda m: np.clip((m - m.min()) / (np.ptp(m) + 1e-9) * 255, 0, 255).astype(np.uint8)  # noqa: E731
        pilha = Image.fromarray(np.vstack([cinza(m) for m in (foto.img, *(x[3] for x in r[:4]))]))
        pilha.resize((pilha.width * 3, pilha.height * 3), Image.LANCZOS).save(a.previa)
    return 0


if __name__ == '__main__':
    sys.exit(main())
