# Exemplo: sump pendurado com bomba impressa

Filtro (sump) que fica pendurado do lado de fora de um aquário de 25 × 12,5 × 17,5 cm (vidro de 3 mm),
com bomba centrífuga impressa movida por um motor DC comum de carrinho (tamanho 130). Em PETG.

## Peças e mesas
| Mesa | Arquivo | Peças | Tempo | PETG | Suporte |
|---|---|---|---|---|---|
| 1 | `3mf/Mesa1_Sump.3mf` | Sump (185 × 91 × 80 mm) | ~5h55 | ~180 g | árvore, só na mesa (garras, bica, dobradiça) |
| 2 | `3mf/Mesa2_Tampa_Capa_Cesto.3mf` | Tampa e capa (viradas), cesto de mídia | ~2h55 | ~105 g | não |
| 3 | `3mf/Mesa3_Bomba.3mf` | Base da voluta, torre, rotor, adaptador do motor, ponteira | ~3h15 | ~58 g | não |

Configuração (igual nas 3): camada 0,2, 4 paredes, 5 topo/fundo, 25% gyroid, brim 5 mm por fora,
bico 240/235 °C, mesa 78 °C (High Temp Plate), ventoinha desligada nas 3 primeiras camadas e 50% depois.
Os `.3mf` usam só perfis de sistema da Ender-3 V3 KE + ajustes; regenere com `python gerar_mesas.py`.

## Como funciona
- **Água:** o tanque alimenta a bomba por mangueira em U invertido (sifão). A bomba joga a água no sump,
  ela passa por baixo da 1ª divisória, atravessa o cesto de mídia, passa por cima da 2ª divisória e volta
  ao tanque pela bica inclinada (com pingadeira). Se a bomba para, o sump drena até nivelar e a bomba fica escorvada.
- **Garras:** 2 × 30 mm de largura, aba de 3 mm, raiz arredondada R1 e reforço a 45°.
  Conta: ~1,1 kg cheio → ~3,6 N por garra → ~1,2 MPa na raiz da aba.
- **Bomba:** a base (voluta) fica no fundo do compartimento; a torre (tampa da voluta + tubo com janelas
  em ponta + anel do motor) é presa por 3 parafusos M3. O rotor sai por cima depois de tirar a torre.
- **Rotor:** 6 pás sob um disco de Ø30; eixo de **Ø10** (era Ø7 × 57 mm e balançaria ao imprimir) com furo Ø2,2
  para colar o eixo do motor (Ø2,0) com **epóxi**; cone anti-respingo logo acima da água.
- **Fixações (intenção):** torre na base com 3 × M3 (orelhas Ø3,4, furo-guia Ø2,5 nas colunas); adaptador na torre
  com 3 × M3; motor no berço por pressão (0,2 mm por lado, medidas típicas do 130) + gota de cola quente.
- **Tampa** com dobradiça (pino de filamento 1,75 mm) que abre até 100°; **capa** do motor sai para cima.

## Montagem
1. Base da bomba no compartimento da bomba (à esquerda); mangueira de sucção na espiga.
2. Rotor na câmara (pás para baixo), torre por cima: 3 × M3 ×8 ou ×10 inox.
3. Eixo do motor colado no furo Ø2,2 do rotor com epóxi; motor no berço do adaptador (gota de cola quente);
   adaptador no anel da torre: 3 × M3 inox. Motor gira **anti-horário visto de cima**.
4. Cesto com a mídia no compartimento do meio. Tampa: passe o filamento de 1,75 mm nas dobradiças.
5. Capa da bomba por cima, com o fio saindo pelo rasgo de trás.

## Material
- 6 parafusos M3 ×8 ou ×10 de inox (rosca direto no plástico, furo-guia Ø2,5).
- Filamento de 1,75 mm para o pino da dobradiça.
- Mangueira de nível de pedreiro 5/16" (8 mm interno).
- Motor DC 130 (as medidas do berço são as típicas; confira com o motor real).

## Limpeza
Saem: tampa (puxar o pino), capa, cesto, motor com adaptador, torre, rotor, base da bomba, ponteira e mangueira.
Ficam fixas só as divisórias e a bica, que são abertas e dá para escovar.

## Arquivos
- `stl/` — peças já na posição de impressão (prefixo = número da mesa).
- `3mf/` — projetos do Orca, já fatiados.
- `fusion/Sump_Pendurado_Bomba.step` — geometria de todas as peças (sem histórico).
