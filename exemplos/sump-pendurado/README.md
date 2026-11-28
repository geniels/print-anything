# Exemplo: sump pendurado com airlift

Filtro (sump) que fica pendurado do lado de fora de um aquário de 25 × 12,5 × 17,5 cm (vidro de 3 mm), em PETG.
A água sobe por **airlift**: uma mini bomba de ar USB (5 V, 1 W) sopra ar no pé de um tubo impresso, e a coluna
de água com bolhas sobe e cai no sump. Nada gira dentro da água. As três versões com bomba centrífuga impressa
estão no histórico (ver "Por que trocou a bomba pelo airlift").

## Peças e mesas
Regra: **menor número de mesas** (cama 220 × 220), separando só quando a configuração precisa ser diferente:

| Mesa | Arquivo | Peças | Tempo | PETG | Diferença |
|---|---|---|---|---|---|
| 1 | `3mf/Mesa1_Sump.3mf` | Sump (185 × 91 × 80 mm) | ~6h05 | ~180 g | suporte em árvore, só na mesa e só onde precisa (garras, bica, dobradiça) |
| 2 | `3mf/Mesa2_Demais_Pecas.3mf` | Tampa e capa (viradas), cesto, tubo do airlift (deitado), filtro | ~4h15 | ~135 g | — |

O sump fica sozinho porque só ele precisa de suporte.

**Variante para aquário de 40 cm de altura** (`3mf/Extra_Airlift_Aquario_40cm.3mf`, ~1h46, ~48 g; imprime no lugar do
tubo e do filtro da Mesa 2). O tubo inteiro teria ~37 cm e não cabe na mesa, então vai em duas partes:
- **Tubo de cima:** igual ao da Mesa 2 (nervura, saída submersa e chaminé), com a perna 30 mm mais longa. O ar entra 120 mm abaixo da água
  (submersão ~0,73).
- **Extensão:** 13,1 × 13,1, com canal 7 × 7. Entra 17 mm no bocal do tubo de cima (0,2 mm por lado, como o filtro) e
  fica 4 mm abaixo do teto do bocal. Tem o bocal do filtro embaixo.
- A emenda fica abaixo da entrada de ar, onde só passa água, e por isso não precisa vedar.
- **Filtro:** igual ao da Mesa 2. Fica a 350 mm da borda do vidro, o que deixa ~17 mm acima de 30 mm de cascalho
  (fundo de vidro de 3 mm).
- Considera o mesmo vidro de 3 mm (garras do sump) e a água até 2 cm abaixo da borda.

Configuração (igual nas duas, fora o suporte): camada 0,2, 4 paredes, 5 topo/fundo, 25% gyroid, brim 5 mm por fora,
bico 240/235 °C, mesa 78 °C (High Temp Plate), ventoinha desligada nas 3 primeiras camadas e 50% depois,
**vazão máxima de 12 mm³/s** (o perfil da Creality deixa 28, e a parede fina sai porosa).
Os `.3mf` usam só perfis de sistema da Ender-3 V3 KE + ajustes; regenere com `python gerar_mesas.py` (ele também confere
a vazão no gcode).

**Antes de mudar qualquer peça,** veja o [REQUISITOS.md](REQUISITOS.md) e rode o `conferir.py` no Fusion depois da mudança.

## Como funciona
- **Água:** o ar entra no pé do tubo, dentro do aquário. A coluna com bolhas fica mais leve, sobe, passa por cima do
  vidro e da parede do sump e desce pela perna do sump, que solta a água 7 mm abaixo da superfície do compartimento
da esquerda (o antigo da bomba). O ar sobe por uma chaminé em cima da ponte. Dali passa por baixo da
  1ª divisória, atravessa o cesto de mídia, passa por cima da 2ª divisória e volta ao tanque pela bica (com pingadeira).
- **Conta do airlift:** água do aquário em Z −20, piso do canal por cima da parede em Z +24 → **subida de ~44 mm**.
  O ar entra em Z −110, **90 mm abaixo da água** → submersão de ~0,67 (airlift rende bem acima de ~0,6).
  Esperado: 1 a 3 litros de água por litro de ar → **~60–100 L/h** com a bomba de ar de 1 W.
- **Tubo do airlift:** perna do aquário 10 × 10 mm (canal 7 × 7) com 70 mm a mais que o tubo de sucção antigo; câmara
  de 16,5 × 16,5 no pé, sem a placa antiga de Ø6,5 (era o gargalo, 33 mm²). Na face de fora, uma **nervura com canal
  de ar Ø2,6** (parede de 2 mm em volta) desce da espiga (Z +29, acima da água, aponta para a esquerda, para o lado da capa; impressa em pé) até um furo Ø2 que solta o ar
  dentro do canal de água, 5 mm acima da câmara. Bolha grande sobe água melhor que bolha fina: **não usar a pedra porosa**.
  A perna do sump termina aberta em Z 0, **7 mm abaixo da água do sump**, então as bolhas não estouram na saída.
  O ar se separa na ponte e sai por uma **chaminé** (até Z +41, 8 mm acima do rasgo da capa), fechada em cima e com
  janela virada para a frente do sump: as gotas caem dentro do sump, longe do rasgo.
- **Sem retorno de água para a bomba de ar:** a espiga fica acima do nível do aquário, então a água no canal de ar só
  sobe até esse nível, com a bomba ligada ou não. Não precisa de válvula de retenção, e a bomba de ar pode ficar em
  qualquer altura.
- **Falta de luz:** o fluxo para, o sump escoa pela bica até a borda e volta a funcionar sozinho. Não tem sifão para escorvar.
- **Filtro:** gaiola com fendas que encaixa no pé do tubo (0,2 mm por lado), com a boca toda aberta (10,35 × 10,35).
  Fica 14 mm acima do vidro do fundo (era 24; o tubo ficava longe do fundo e ganhou 10 mm).
- **Garras:** 2 × 30 mm de largura, aba de 3 mm, raiz arredondada R1 e reforço a 45°.
  Conta: ~1,1 kg cheio → ~3,6 N por garra → ~1,2 MPa na raiz da aba.
- **Tampa** com dobradiça (pino de filamento 1,75 mm) que abre até 100°; furos do pino **ovais** na tampa (ver abaixo).
- **Capa** sobre o compartimento de entrada: segura o tubo pelo rasgo e abafa o barulho das bolhas. Lábio de 5,5 mm
  com 8 **costelas de pressão** (0,3 mm de aperto).

## Por que trocou a bomba pelo airlift
A bomba centrífuga impressa (motor FF-180PA de 3,2 V em cima, voluta no fundo) teve três versões, e todas
trepidaram: o eixo do motor e o do rotor precisam ficar alinhados com ~0,2 mm, mas entre eles havia quatro peças
impressas (base, torre, adaptador, berço) e o motor preso por pressão.
- **v2:** rotor colado no latão do eixo do motor, ~60 mm em balanço → raspava na saia da voluta, mesmo com calços.
- **v3:** rotor em eixo fixo (raio de bicicleta Ø2 colado na base) e motor acoplado por lâmina num rasgo com 0,5 mm
  de folga → embaixo parou de bater, mas a lâmina batia no rasgo (o torque do motor DC pulsa) e fazia barulho.
- A vibração e o atrito viraram carga: o motor esquentava, e um queimou.

Lição: acoplamento rígido nas duas pontas com várias peças impressas no meio não fecha. O airlift elimina o problema.

## Resultado dos testes e o que mudou
| Observado | Causa | Mudança |
|---|---|---|
| Tampa não fechava na frente | pino forçava a traseira (furos impressos deitados cedem ~0,1–0,2 mm); a 4 mm da borda, isso levanta ~3 mm a 65 mm na frente | furo oval na tampa (0,8 mm para baixo); nas já impressas, broca de 2,5 mm só na tampa |
| Capa frouxa, caía | lábio de 1,5 mm com 0,3 mm de folga | lábio de 5,5 mm + costelas de pressão |
| Bomba não voltava após queda de energia | sifão: junta da espiga acima d'água puxava ar | tubo rígido sem juntas acima d'água; agora o airlift não depende de sifão |
| Tubo no encaixe e filtro no bocal só entraram lixando; parede frágil danificou | 0,1 mm de folga por lado entre duas peças impressas | 0,2 por lado |
| Bocal do filtro saiu com fios soltos | o bocal estava solto no ar sobre a gaiola oca | funil a 45° no filtro |
| Cesto: ninho de fios no começo do piso (2 impressões) | barras do piso com 1,95 mm de balanço de cada lado das costelas, 76 mm de comprimento | chanfro 45° sob as barras |
| Válvula de pé deixava a água descer; garrinhas da válvula quebraram | sede impressa deitada; colunas de 2 × 2 mm com dedo | sem válvula: o airlift não precisa |
| Bomba centrífuga trepidava, fazia barulho e queimou um motor (v2 e v3) | desalinhamento entre motor e rotor (ver acima) | **airlift** |
| Airlift (4ª versão), testado | — | **funcionou** ("ficou bom") |
| Furos no topo da nervura do ar, o ar vazava (2 tubos) | 1,2 mm de parede sobre o canal de ar, justo no topo do tubo deitado (última camada); preenchimento sólido a 23 mm³/s | parede de 2 mm em volta do canal; vazão máxima de 12 mm³/s |
| Gotas saltavam pelo rasgo da capa e molhavam a parede de fora | as bolhas estouravam na boca do tubo, 3 mm acima d'água e encostada no rasgo | boca 7 mm abaixo d'água + chaminé de respiro com janela para a frente |
| Tubo ficava longe do fundo do aquário de 17,5 | filtro a 24 mm do vidro | perna +10 mm (acima da injeção, que também desceu): filtro a 14 mm |
| Mangueira de ar folgada na espiga; entrava pelo lado direito | espiga Ø5→Ø3,6 fina demais para a mangueira de silicone; espiga apontando para o meio do sump | espiga Ø6→Ø4,6, para a esquerda (tubo espelhado; continua deitado reto na mesa) |

## Montagem
0. Faça os testes de cada peça do [REQUISITOS.md](REQUISITOS.md) (o tubo no balde vem primeiro).
1. Filtro no pé do tubo do airlift (encaixe por pressão).
2. Tubo por cima do vidro e da parede do sump, com a perna curta e a chaminé no compartimento da esquerda.
3. Mangueira de silicone da bomba de ar na espiga do tubo (a espiga afina de Ø6 para Ø4,6; com Ø5 a mangueira ficou folgada e soltava). A pedra porosa não vai.
4. Cesto com a mídia no compartimento do meio. Tampa: passe o filamento de 1,75 mm nas dobradiças.
5. Capa por cima do compartimento da esquerda, com o tubo no rasgo.
6. Bomba de ar em qualquer lugar fora d'água, sobre espuma ou borracha para não passar zumbido para o móvel.

## Material
- Mini bomba de ar USB 5 V / 1 W (corpo 75 × 30 mm) com a mangueira de silicone que vem com ela.
- Filamento de 1,75 mm para o pino da dobradiça.

## Limpeza
Saem: tampa (puxar o pino), capa, cesto, tubo e filtro. O canal de ar só leva ar; se entupir, sopre pela espiga.
Ficam fixas só as divisórias e a bica, que são abertas e dá para escovar.

## Arquivos
- `stl/` — peças já na posição de impressão (prefixo = número da mesa).
- `3mf/` — projetos do Orca, já fatiados.
- `REQUISITOS.md` — o que o projeto inteiro precisa cumprir; `conferir.py` confere no Fusion.
- `fusion/Sump_Pendurado_Bomba.step` — geometria de todas as peças, inclusive as da bomba antiga (sem histórico).
