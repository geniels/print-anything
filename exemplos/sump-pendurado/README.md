# Exemplo: sump pendurado com bomba impressa

Filtro (sump) que fica pendurado do lado de fora de um aquário de 25 × 12,5 × 17,5 cm (vidro de 3 mm),
com bomba centrífuga impressa movida por um motor DC **FF-180PA (3,2 V)**, da família do 130. Em PETG.

## Peças e mesas
Regra: **menor número de mesas** (cama 220 × 220), separando só quando a configuração precisa ser diferente:

| Mesa | Arquivo | Peças | Tempo | PETG | Diferença |
|---|---|---|---|---|---|
| 1 | `3mf/Mesa1_Sump.3mf` | Sump (185 × 91 × 80 mm) | ~5h56 | ~180 g | suporte em árvore, só na mesa e só onde precisa (garras, bica, dobradiça) |
| 2 | `3mf/Mesa2_Demais_Pecas.3mf` | Tampa e capa (viradas), cesto, base da bomba, torre, rotor, acionador (virado), adaptador, tubo de sucção (deitado), molde do disco | ~6h39 | ~185 g | — |
| 3 | `3mf/Mesa3_Filtro_Valvula.3mf` | Filtro com a sede da válvula de pé | ~0h20 | ~3 g | ironing, para a sede ficar lisa |

O sump fica sozinho porque só ele precisa de suporte. Já o filtro fica separado: com ele, o ironing valeria para a Mesa 2
inteira (~2h a mais), contra uma mesa de 19 minutos.

Configuração (igual nas três, fora o suporte e o ironing): camada 0,2, 4 paredes, 5 topo/fundo, 25% gyroid, brim 5 mm por fora,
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
- **Motor (medido):** corpo 20 × 15 × 31 mm, anel da frente Ø5,7 × 2, saliência traseira 3 mm, terminais +4,5 mm.
  foi cortado e o **cilindro virou o acoplamento**. Alimentar com ~3,3 V (conversor de 5 V), não 5 V direto.
- **Rotor em eixo fixo (3ª versão):** um **raio de bicicleta de inox Ø2 × 57 mm** fica colado num pino da base
  (furo Ø2,2, 16 mm de fundo) que sobe pelo olho da voluta. O rotor (6 pás sob um disco de Ø30, eixo Ø10, cone
  anti-respingo) gira nele por um furo Ø2,4 de 42 mm (boca com chanfro de 0,5 mm, porque nasce na 1ª camada) e fica apoiado no topo do pino, com as pás a 0,95 mm do fundo.
  O motor só gira o rotor: um **acionador** colado com epóxi no cilindro de latão do eixo (Ø5 × 9; o pino fora de
  centro, de máquina de cortar cabelo, foi cortado) desce uma lâmina de 2,4 × 7,5 mm num rasgo de 3,4 mm no topo do
  rotor, com 0,5 mm de folga de cada lado e 1 mm em cima e embaixo. Assim o motor torto não empurra o rotor.
  Alimentar com ~3,3 V (conversor de 5 V), não 5 V direto.
  Antes (2ª versão) o rotor era colado no latão e ficava ~60 mm pendurado, com gabarito de colagem; trepidava e
  raspava na saia da voluta (0,55 mm de folga), mesmo com calços.
- **Fixações (intenção):** torre na base com 3 × M3 (orelhas Ø3,4, furo-guia Ø2,5 nas colunas); adaptador na torre
  com 3 × M3; motor no berço por pressão (0,2 mm por lado, medida confirmada) + gota de cola quente; furo Ø6,1 centra
  o anel da frente. Capa 5 mm mais alta que no 1º desenho: 4,5 mm livres acima dos terminais para a solda.
- **Placa separadora:** a base do adaptador do motor vai até quase as paredes da capa (52 × 56 mm, por dentro do
  degrau interno da capa) e separa o ar úmido do compartimento da bomba do espaço do motor, que respira pelas frestas
  da capa. Recorte em U para a mangueira entrar de lado; o fio passa por cima da placa até o rasgo de trás.
- **Sucção rígida (2ª versão):** a mangueira deu lugar a um tubo de PETG de 10 × 10 mm (canal 7 × 7) que desce no
  aquário, passa por cima do vidro e da parede do sump pelo rasgo da capa e encaixa na base **abaixo do nível mínimo da
  água**. Sem junta acima d'água, o sifão não puxa ar. Na ponta do aquário, **válvula de pé no filtro** (3ª versão): o bocal do filtro tem no topo a **sede Ø7 impressa em pé** (topo liso, com ironing) e 4 cantos maciços que centralizam o disco de câmara de ar (Ø11, cortado com o molde) e, com um lábio a 45°, o seguram abaixo do teto (sobem até ~2,6 mm). Menor passagem dentro da válvula: ~45 mm² em volta do disco, acima do furo Ø6,5 do tubo (33 mm²), que continua sendo o limite. O disco vai solto sobre a sede, com a curvatura para cima, e o filtro encaixa no bocal do tubo. A sede antiga do tubo (impressa deitada, com linhas de camada) vazava.
  bicicleta (Ø11, cortado com o molde) solto numa câmara sobre uma sede de Ø6,5 — abre ao puxar, fecha quando a bomba
  para e o tubo continua cheio. O disco entra dobrado pelo furo da sede. Filtro encaixa embaixo.
- **Aletas** na base: travam a bomba no compartimento (0,5 mm das paredes), junto com o encaixe do tubo.
- **Tampa** com dobradiça (pino de filamento 1,75 mm) que abre até 100°; furos do pino **ovais** na tampa (ver abaixo).
- **Capa** do motor sai para cima; lábio de 5,5 mm com 8 **costelas de pressão** (0,3 mm de aperto) para não cair.

## Resultado do 1º teste (impresso e montado) e o que mudou
| Observado | Causa | Mudança |
|---|---|---|
| Tampa não fechava na frente | pino forçava a traseira (furos impressos deitados cedem ~0,1–0,2 mm); a 4 mm da borda, isso levanta ~3 mm a 65 mm na frente | furo oval na tampa (0,8 mm para baixo); nas já impressas, broca de 2,5 mm só na tampa |
| Capa frouxa, caía | lábio de 1,5 mm com 0,3 mm de folga | lábio de 5,5 mm + costelas de pressão |
| Bomba não voltava após queda de energia | sifão: junta da espiga acima d'água puxava ar | tubo rígido sem juntas acima d'água + válvula de pé |
| Bomba bamba no compartimento | nada a prendia | aletas + encaixe do tubo |
| Barulho e batida de 0–2 mm a seco | rotor de ~60 mm em balanço | na água estabiliza e fica quase silencioso; nunca ligar a seco |
| Motor muito quente | FF-180 de 3,2 V ligado em 5 V | usar ~3,3 V |
| Tubo no encaixe da base e filtro no bocal só entraram lixando; parede frágil danificou | 0,1 mm de folga por lado entre duas peças impressas | 0,2 por lado (furo 10,4; bocal do filtro 13,1) e bloco do encaixe 14,4 (parede 2 mm) |
| Bocal do filtro e cantos do encaixe da base saíram com fios soltos | o bocal estava solto no ar sobre a gaiola oca; os cantos do encaixe, 14 mm no ar | funil a 45° no filtro; encaixe da base preenchido até a mesa |
| Em 3 V (2ª versão): vazão ~3× a da 1ª | tubo rígido + válvula de pé | — |
| Cesto: ninho de fios no começo do piso (2 impressões), depois a impressora se recuperou | barras do piso com 1,95 mm de balanço de cada lado das costelas, 76 mm de comprimento | chanfro 45° sob as barras (canais e fendas continuam abertos) |
| Rotor trepidando e raspando na saia da voluta, mesmo com calços (2ª versão) | rotor colado no motor, ~60 mm em balanço; 0,55 mm de folga até o fundo | eixo fixo (raio de bicicleta) na base + acionador de lâmina com folga; folga 0,95 mm |
| Garrinhas da válvula (colunas de 2 × 2 mm com dedo) quebraram | coluna fina com balanço na ponta | cantos maciços em triângulo com lábio a 45° |
| Válvula de pé deixava a água descer | sede impressa deitada (sulcos das camadas) e disco curvo | sede nova no filtro, impressa em pé com ironing; disco com a barriga para cima |

## Montagem
1. Base da bomba no compartimento da bomba (à esquerda); mangueira de sucção na espiga.
2. Eixo: corte 57 mm de um raio de bicicleta de inox a partir da ponta com rosca, lixe o corte e rosqueie a ponta
   com rosca no furo do pino da base com epóxi (devagar, com alicate), bem em pé. Rotor no eixo (pás para baixo; deve girar solto, se pegar passe uma broca de 2,4 mm).
   Torre por cima: 3 × M3 ×8 ou ×10 inox.
3. Acionador: epóxi no latão do motor, encaixe o acionador até o fundo e deixe curar com o motor em pé.
   Motor no berço do adaptador (gota de cola quente); desça o conjunto pela torre com a lâmina entrando no rasgo do
   rotor e prenda o adaptador com 3 × M3 inox. O rotor deve girar com folga ao mexer o motor. Gira **anti-horário visto de cima**.
4. Cesto com a mídia no compartimento do meio. Tampa: passe o filamento de 1,75 mm nas dobradiças.
5. Capa da bomba por cima, com o fio saindo pelo rasgo de trás.

## Material
- 6 parafusos M3 ×8 ou ×10 de inox (rosca direto no plástico, furo-guia Ø2,5).
- Filamento de 1,75 mm para o pino da dobradiça.
- Raio de bicicleta de inox Ø2 (eixo do rotor, 57 mm a partir da ponta com rosca) e epóxi.
- Mangueira de nível de pedreiro 5/16" (8 mm interno).
- Motor DC 130 (as medidas do berço são as típicas; confira com o motor real).

## Limpeza
Saem: tampa (puxar o pino), capa, cesto, motor com adaptador, torre, rotor, base da bomba, ponteira e mangueira.
Ficam fixas só as divisórias e a bica, que são abertas e dá para escovar.

## Arquivos
- `stl/` — peças já na posição de impressão (prefixo = número da mesa).
- `3mf/` — projetos do Orca, já fatiados.
- `fusion/Sump_Pendurado_Bomba.step` — geometria de todas as peças (sem histórico).
