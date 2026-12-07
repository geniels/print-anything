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
BOMBA = ['Tubo de succao M', 'Filtro do airlift', 'Bomba M - base', 'Bomba M - rotor', 'Bomba M - bucha', 'Bomba M - tampa',
         'Bomba M - disco do motor', 'Bomba M - suporte do motor']
ACOPLE = ['Bomba M - torre', 'Bomba M - luva do motor', 'Bomba M - luva do eixo']   # motor em cima, mangueira até o raio
IMPRESSAS = FIXOS + CONJUNTOS['aquário 17,5'] + CONJUNTOS['aquário 40'] + BOMBA + ACOPLE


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

# bomba com acoplamento magnético (motor seco embaixo do fundo do sump)
t = body('Tubo de succao M')
paredes = [espessura(t, 51, -8.5, z, dx, dy) for z in (-10, 0, 15) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
paredes += [espessura(t, 51, 8, z, dx, dy) for z in (10, 20) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
req('B1', 'sucção: parede >= 2 mm acima da água do aquário (não pode entrar ar)', min(paredes) >= 1.95, f'mín {min(paredes)} mm')
zj = min(z / 10 for z in range(-300, 0) if solido(t, 46.5, 32.5, z / 10))
req('B2', 'sucção: encaixe tubo/tampa abaixo da água com a bomba parada (Z -20)', zj <= AGUA_AQUARIO - 3, f'Z {zj:+}')
mm = app.measureManager
folgas = [round(mm.measureMinimumDistance(body('Bomba M - rotor'), body(n)).value * 10, 2) for n in ('Bomba M - base', 'Bomba M - tampa')]
req('B3', 'rotor: folga >= 0,7 mm para a base e a tampa (só encosta no ferrolho)', min(folgas) >= 0.7, f'{folgas} mm')
imas = sorted(caixa_mm(b)[2] for b in R.bRepBodies if b.name.startswith('Ima de HD'))
vao = round(imas[2] - (imas[0] + 4), 2)
req('B4', 'vão entre os ímãs sem calço <= 6 mm', vao <= 6, f'{vao} mm')
b = body('Bomba M - base')
piso = all(solido(b, 25 + r * math.cos(g * math.pi / 12), 32.5 + r * math.sin(g * math.pi / 12), -52.4) for r in (6, 10, 14, 18) for g in range(24))
furo = round(2 * min(r / 100 for r in range(0, 400) if solido(b, 25 + r / 100, 32.5, -50)), 2)
req('B5', 'base: piso inteiro em volta do pino e furo >= 3,7 mm (entra sem força)', piso and furo >= 3.7, f'piso {"inteiro" if piso else "vazado"}, furo {furo} mm')
sob = sobreposicoes(BOMBA + FIXOS + ['Motor FF-180 embaixo (ref)', 'Ferrolho SC (ref)', 'Toquinho inox Ø2 x 3 (ref)'])
req('R5', 'bomba magnética: nenhuma peça montada invade outra', not sob, '; '.join(sob) or 'nenhuma')
sob = sobreposicoes(BOMBA[:6] + ACOPLE + FIXOS + ['Adaptador do motor', 'Motor FF-180 (ref)', 'Ferrolho SC (ref)',
                                                'Eixo - raio inox Ø2 x 53 (ref)', 'Mangueira de silicone ~13 mm (ref)'])
req('R5', 'bomba com mangueira: nenhuma peça montada invade outra', not sob, '; '.join(sob) or 'nenhuma')
zm = caixa_mm(body('Mangueira de silicone ~13 mm (ref)'))[2]
req('B6', 'mangueira do acople >= 2 mm acima da água do sump (não gira na água nem espirra no motor)', zm >= AGUA_SUMP + 2, f'Z {zm:+}')

for n in IMPRESSAS:
    c = caixa_mm(body(n))
    lados = sorted([c[3] - c[0], c[4] - c[1], c[5] - c[2]])
    req('R6', f'{n}: cabe na mesa com brim', lados[2] + 2 * BRIM <= MESA and lados[1] + 2 * BRIM <= MESA,
        f'{lados[2]:.1f} x {lados[1]:.1f} mm')

RELATORIO = chr(10).join(res)
