"""Lista as regiões de uma peça (STL) que imprimem "no ar".

Uso: python stl_balancos.py peca.stl [--angulo 45]

Agrupa por altura (Z) as faces viradas para baixo mais inclinadas que o ângulo
limite e que não estão encostadas na mesa. Serve para decidir se um alerta de
suporte do fatiador importa: área grande e plana no meio da peça = ponte ou
suporte; poucos mm² = degrau desprezível. Use o STL já na posição de impressão.
"""
import argparse
import math
import struct
import sys
from collections import defaultdict


def ler_stl(caminho):
    with open(caminho, 'rb') as f:
        dados = f.read()
    if dados[:5] == b'solid' and b'facet' in dados[:300]:  # STL em texto
        vs = [tuple(map(float, l.split()[1:4])) for l in dados.decode(errors='ignore').splitlines() if l.strip().startswith('vertex')]
        return [vs[i:i + 3] for i in range(0, len(vs) - 2, 3)]
    n = struct.unpack('<I', dados[80:84])[0]
    out = []
    for i in range(n):
        v = struct.unpack('<12f', dados[84 + 50 * i:84 + 50 * i + 48])
        out.append((v[3:6], v[6:9], v[9:12]))
    return out


def balancos(triangulos, angulo=45.0, folga_mesa=0.3):
    """{(z, 'plana'|'inclinada'): área mm²} das faces para baixo além do ângulo."""
    zmin = min(p[2] for t in triangulos for p in t)
    limite = -math.cos(math.radians(angulo))
    grupos = defaultdict(float)
    for a, b, c in triangulos:
        u = [b[i] - a[i] for i in range(3)]
        w = [c[i] - a[i] for i in range(3)]
        n = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
        tam = math.sqrt(sum(x * x for x in n))
        if tam == 0:
            continue
        nz = n[2] / tam
        z = (a[2] + b[2] + c[2]) / 3
        if nz < limite - 0.01 and z > zmin + folga_mesa:
            grupos[(round(z - zmin, 1), 'plana' if nz < -0.99 else 'inclinada')] += tam / 2
    return dict(grupos)


def main(argv=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('stl')
    ap.add_argument('--angulo', type=float, default=45.0, help='ângulo a partir do qual conta como balanço')
    ap.add_argument('--minimo', type=float, default=1.0, help='ignora grupos menores que isso (mm²)')
    a = ap.parse_args(argv)
    g = balancos(ler_stl(a.stl), a.angulo)
    linhas = [(k, v) for k, v in sorted(g.items()) if v >= a.minimo]
    if not linhas:
        print('Nenhum balanço relevante: imprime sem suporte.')
        return 0
    print(f'{"Z (mm)":>7}  {"tipo":<9}  área (mm²)')
    for (z, tipo), area in linhas:
        print(f'{z:7.1f}  {tipo:<9}  {area:8.1f}')
    print(f'Total: {sum(v for _, v in linhas):.0f} mm²')
    return 0


if __name__ == '__main__':
    sys.exit(main())
