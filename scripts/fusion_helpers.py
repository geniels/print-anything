"""Funções auxiliares para modelar no Fusion 360 pelo MCP (ferramenta execute_code).

Uso no MCP comunitário (ferramenta execute_code):
    exec(open(r'<caminho>/fusion_helpers.py', encoding='utf-8').read())

Uso no MCP oficial da Autodesk (fusion_mcp_execute, featureType "script"): o script precisa de
`def run(_context: str)` e devolve o resultado por print(); não capture exceções.
    def run(_context: str):
        ns = {}
        exec(open(r'<caminho>/fusion_helpers.py', encoding='utf-8').read(), ns)
        print(ns['vol'](ns['body']('Sump')))
Só leitura: passe readOnly=true (roda até com um comando do Fusion aberto).

Convenção: todas as funções recebem milímetros; a API do Fusion trabalha em cm
e a conversão é feita aqui. Corpos sólidos via TemporaryBRepManager entram no
projeto por um BaseFeature (funciona em modo paramétrico).
"""
import adsk.core, adsk.fusion, math, os

app = adsk.core.Application.get()
design = adsk.fusion.Design.cast(app.activeProduct)
R = design.rootComponent
F = R.features
TB = adsk.fusion.TemporaryBRepManager.get()
FO = adsk.fusion.FeatureOperations


def P(x, y, z): return adsk.core.Point3D.create(x / 10, y / 10, z / 10)
def V(mm): return adsk.core.ValueInput.createByReal(mm / 10)
def vol(b): return round(b.volume * 1000, 1)  # mm³ — compare SEMPRE com a conta feita à mão
def body(nome): return next((b for b in R.bRepBodies if b.name == nome), None)
def near(a, b, t=0.05): return abs(a - b) < t


def col(*itens):
    c = adsk.core.ObjectCollection.create()
    for x in itens:
        c.add(x)
    return c


def caixa_mm(b):
    bb = b.boundingBox
    return [round(v * 10, 2) for v in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)]


def plano(tipo, desloc):
    base = {'XY': R.xYConstructionPlane, 'XZ': R.xZConstructionPlane, 'YZ': R.yZConstructionPlane}[tipo]
    if abs(desloc) < 1e-9:
        return base
    pi = R.constructionPlanes.createInput()
    pi.setByOffset(base, V(desloc))
    p = R.constructionPlanes.add(pi)
    p.isLightBulbOn = False
    return p


def prisma(tipo, desloc, pontos3d, meia_espessura, op=None, alvo=None):
    """Polígono em coordenadas do MODELO (mm), extrudado simétrico: espessura total = 2*meia_espessura.
    Os eixos do esboço não batem com X/Y/Z do modelo (ex.: no plano YZ); modelToSketchSpace evita errar."""
    sk = R.sketches.add(plano(tipo, desloc))
    L = sk.sketchCurves.sketchLines
    q = [sk.modelToSketchSpace(P(*p)) for p in pontos3d]
    for i in range(len(q)):
        L.addByTwoPoints(q[i], q[(i + 1) % len(q)])
    perfil = max(sk.profiles, key=lambda p: p.areaProperties().area)
    ei = F.extrudeFeatures.createInput(perfil, op if op is not None else FO.NewBodyFeatureOperation)
    ei.setSymmetricExtent(V(2 * meia_espessura), True)  # True = valor é o comprimento TOTAL
    if alvo is not None:
        ei.participantBodies = [alvo]
    return F.extrudeFeatures.add(ei)


def tbody(tb, nome):
    bf = F.baseFeatures.add()
    bf.startEdit()
    R.bRepBodies.add(tb, bf)
    bf.finishEdit()
    b = bf.bodies.item(0)
    b.name = nome
    return b


def cil(x, y, z0, z1, r): return TB.createCylinderOrCone(P(x, y, z0), r / 10, P(x, y, z1), r / 10)
def cone(x, y, z0, r0, z1, r1): return TB.createCylinderOrCone(P(x, y, z0), r0 / 10, P(x, y, z1), r1 / 10)


def caixa(x0, y0, z0, x1, y1, z1):
    ob = adsk.core.OrientedBoundingBox3D.create(P((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2),
                                                adsk.core.Vector3D.create(1, 0, 0), adsk.core.Vector3D.create(0, 1, 0),
                                                (x1 - x0) / 10, (y1 - y0) / 10, (z1 - z0) / 10)
    return TB.createBox(ob)


def tb_op(a, b, op):
    """op: 0 união, 1 interseção, 2 diferença. Modifica e retorna `a`."""
    tipos = [adsk.fusion.BooleanTypes.UnionBooleanType, adsk.fusion.BooleanTypes.IntersectionBooleanType,
             adsk.fusion.BooleanTypes.DifferenceBooleanType]
    TB.booleanOperation(a, b, tipos[op])
    return a


def combinar(alvo, ferramentas, op='join'):
    ci = F.combineFeatures.createInput(alvo, col(*ferramentas))
    ci.operation = {'join': FO.JoinFeatureOperation, 'cut': FO.CutFeatureOperation}[op]
    ci.isKeepToolBodies = False
    return F.combineFeatures.add(ci)


def aplicar(alvo, tb, op='join'):
    return combinar(alvo, [tbody(tb, 'tmp')], op)


def arestas(b, cond):
    """cond(caixa_mm_da_aresta, aresta) -> bool."""
    out = []
    for e in b.edges:
        bb = e.boundingBox
        v = [x * 10 for x in (bb.minPoint.x, bb.minPoint.y, bb.minPoint.z, bb.maxPoint.x, bb.maxPoint.y, bb.maxPoint.z)]
        if cond(v, e):
            out.append(e)
    return out


def arredondar(lista, r):
    fi = F.filletFeatures.createInput()
    fi.addConstantRadiusEdgeSet(col(*lista), V(r), False)
    return F.filletFeatures.add(fi)


def chanfrar(lista, d):
    ci = F.chamferFeatures.createInput2()
    ci.chamferEdgeSets.addEqualDistanceChamferEdgeSet(col(*lista), V(d), False)
    return F.chamferFeatures.add(ci)


def dentro(b, x, y, z):
    return b.pointContainment(P(x, y, z)) == adsk.fusion.PointContainment.PointInsidePointContainment


def interferencias(ignorar_prefixo=('Agua',)):
    """Pares de corpos que se sobrepõem, com o volume da sobreposição (mm³). Lista vazia = ok."""
    corpos = [b for b in R.bRepBodies if not b.name.startswith(ignorar_prefixo)]
    ii = design.createInterferenceInput(col(*corpos))
    ii.areCoincidentFacesIncluded = False
    return [(r.entityOne.name, r.entityTwo.name, round(r.interferenceBody.volume * 1000, 3))
            for r in design.analyzeInterference(ii)]


def foto(visiveis, olho, alvo, arquivo, w=1200, h=850):
    """Mostra só os corpos `visiveis`, posiciona a câmera (mm) e salva PNG."""
    for b in R.bRepBodies:
        b.isVisible = b.name in visiveis
    vp = app.activeViewport
    cam = vp.camera
    cam.isSmoothTransition = False
    cam.target, cam.eye = P(*alvo), P(*olho)
    cam.upVector = adsk.core.Vector3D.create(0, 0, 1)
    vp.camera = cam
    vp.fit()
    vp.saveAsImageFile(arquivo, w, h)


def girar_copia(b, graus, eixo=(1, 0, 0), nome=None):
    """Cópia temporária girada em torno do centro da caixa (ex.: tampa virada para imprimir)."""
    tb = TB.copy(b)
    c = b.boundingBox
    centro = adsk.core.Point3D.create(*[(getattr(c.minPoint, k) + getattr(c.maxPoint, k)) / 2 for k in 'xyz'])
    m = adsk.core.Matrix3D.create()
    m.setToRotation(math.radians(graus), adsk.core.Vector3D.create(*eixo), centro)
    TB.transform(tb, m)
    return tbody(tb, nome or b.name + ' (girada)')


def exportar_stl(b, caminho, girar_x=0):
    """Exporta já na posição de impressão. O corpo precisa estar VISÍVEL (oculto falha calado).
    Cópias giradas são removidas da linha do tempo no fim."""
    tl = design.timeline
    marca = tl.count
    alvo = girar_copia(b, girar_x) if girar_x else b
    alvo.isVisible = True
    o = design.exportManager.createSTLExportOptions(alvo, caminho)
    o.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
    ok = design.exportManager.execute(o)
    if tl.count > marca:
        tl.markerPosition = marca
        tl.deleteAllAfterMarker()
    return ok and os.path.exists(caminho)


def teste_dobradica(movel, eixo_ponto, eixo_dir, fixos, ate=105, passo=1):
    """Gira cópias de `movel` em torno do eixo (mm) e retorna o 1º ângulo que bate em `fixos`."""
    for g in range(0, ate + 1, passo):
        tb = TB.copy(movel)
        m = adsk.core.Matrix3D.create()
        m.setToRotation(math.radians(g), adsk.core.Vector3D.create(*eixo_dir), P(*eixo_ponto))
        TB.transform(tb, m)
        for f in fixos:
            t = TB.copy(tb)
            TB.booleanOperation(t, TB.copy(f), adsk.fusion.BooleanTypes.IntersectionBooleanType)
            if t.volume > 1e-6:
                return g, f.name
    return None
