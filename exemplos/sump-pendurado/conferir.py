"""Confere no Fusion os requisitos mensuráveis do sump (ver REQUISITOS.md). Rodar antes de exportar qualquer peça.

No execute_code do MCP:
    PASTA_REPO = r'<pasta do repositório>'
    exec(open(PASTA_REPO + '/exemplos/sump-pendurado/conferir.py', encoding='utf-8').read())
    RELATORIO
"""
import os
exec(open(os.path.join(PASTA_REPO, 'scripts', 'fusion_helpers.py'), encoding='utf-8').read())

AGUA_AQUARIO, AGUA_SUMP, PISO_PONTE = -20.0, 7.0, 24.0   # Z (mm); vidro do aquário em Y −3..0
RASGO_CAPA_TOPO = 33.1                                    # topo do rasgo da capa por onde passa o tubo
CANAL_AR = (44.0, -8.5, 1.3)                              # x, y, raio do canal de ar na nervura
MESA, BRIM = 220.0, 5.0

CONJUNTOS = {   # o que fica montado junto (os dois tubos ocupam o mesmo lugar, então são conferidos separados)
    'aquário 17,5': ['Tubo do airlift', 'Filtro do airlift'],
    'aquário 40': ['Airlift 40cm - tubo de cima', 'Airlift 40cm - extensao', 'Airlift 40cm - filtro'],
}
FIXOS = ['Sump', 'Capa da bomba', 'Tampa do sump', 'Cesto de midia']
PERMITIDAS = {('Capa da bomba', 'Sump')}   # costelas de pressão da capa: 0,3 mm de aperto de propósito
IMPRESSAS = FIXOS + CONJUNTOS['aquário 17,5'] + CONJUNTOS['aquário 40']


def solido(b, x, y, z): return dentro(b, x, y, z)


def espessura(b, x, y, z, dx, dy, passo=0.05, ate=10):
    """Anda de (x,y) para fora até sair do sólido; devolve quanto andou dentro dele."""
    d = 0
    while d < ate and not solido(b, x + dx * d, y + dy * d, z):   # atravessa o vazio do canal
        d += passo
    ini = d
    while d < ate and solido(b, x + dx * d, y + dy * d, z):
        d += passo
    return round(d - ini, 2)


def z_min_perna_sump(b):   # boca da perna que fica dentro do sump (Y > 2,5)
    z = 20.0   # meio da parede da perna (X 46..47,5)
    while z > -60 and solido(b, 46.6, 8, z - 0.1):
        z -= 0.1
    return round(z, 1)


def z_injecao(b):   # fundo do canal de ar = injeção
    z = 20.0
    while z > -400 and not solido(b, CANAL_AR[0], CANAL_AR[1], z - 0.1):
        z -= 0.1
    return round(z + CANAL_AR[2], 1)


def sobreposicoes(nomes):
    corpos = [body(n) for n in nomes]
    ii = design.createInterferenceInput(col(*corpos))
    ii.areCoincidentFacesIncluded = False
    return [f'{r.entityOne.name} x {r.entityTwo.name} ({r.interferenceBody.volume * 1000:.2f} mm³)'
            for r in design.analyzeInterference(ii)
            if tuple(sorted((r.entityOne.name, r.entityTwo.name))) not in PERMITIDAS]


res = []
def req(cod, texto, ok, medido): res.append(f"{'OK   ' if ok else 'FALHA'} {cod} {texto}: {medido}")


for nome_conj, pecas in CONJUNTOS.items():
    t = body(pecas[0])
    paredes = [espessura(t, CANAL_AR[0], CANAL_AR[1], z, dx, dy)
               for z in (-60, 0, 20) for dx, dy in ((-1, 0), (0, 1), (0, -1))]
    req('R1', f'{nome_conj}: parede em volta do canal de ar >= 2 mm', min(paredes) >= 1.95, f'mín {min(paredes)} mm')
    zb = z_min_perna_sump(t)
    req('R2', f'{nome_conj}: boca da perna do sump >= 3 mm abaixo da água do sump (Z {AGUA_SUMP:+})',
        zb <= AGUA_SUMP - 3, f'Z {zb:+}')
    topo = caixa_mm(t)[5]
    req('R3', f'{nome_conj}: respiro do ar acima do rasgo da capa (+5 mm)', topo >= RASGO_CAPA_TOPO + 5, f'Z {topo:+}')
    zi = z_injecao(t)
    sub = (AGUA_AQUARIO - zi) / (PISO_PONTE - zi)
    req('R4', f'{nome_conj}: submersão do airlift >= 0,6', sub >= 0.6, f'{sub:.2f} (injeção em Z {zi:+})')
    sob = sobreposicoes(pecas + FIXOS)
    req('R5', f'{nome_conj}: nenhuma peça montada invade outra', not sob, '; '.join(sob) or 'nenhuma')

for n in IMPRESSAS:
    c = caixa_mm(body(n))
    lados = sorted([c[3] - c[0], c[4] - c[1], c[5] - c[2]])
    req('R6', f'{n}: cabe na mesa com brim', lados[2] + 2 * BRIM <= MESA and lados[1] + 2 * BRIM <= MESA,
        f'{lados[2]:.1f} x {lados[1]:.1f} mm')

RELATORIO = chr(10).join(res)
