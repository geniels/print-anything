# Exemplo: sump pendurado (bomba magnética ou airlift)

Filtro (sump) que fica pendurado do lado de fora de um aquário de 25 × 12,5 × 17,5 cm (vidro de 3 mm), em PETG.
Duas formas de levar a água do aquário para o sump, com o mesmo sump, tampa, capa e cesto:
- **Bomba com acoplamento magnético** (Mesa 3, a atual): motor seco embaixo do sump, rotor dentro d'água puxado por
  ímãs de HD através do fundo, que continua sem furo. Ver "Bomba com acoplamento magnético".
- **Airlift** (Mesa 2, testado e funcionou; pausado): bomba de ar USB sopra ar no pé de um tubo impresso.

As três versões com bomba centrífuga de eixo direto estão no histórico (ver "Por que trocou a bomba pelo airlift").

## Peças e mesas
Regra: **menor número de mesas** (cama 220 × 220), separando só quando a configuração precisa ser diferente:

| Mesa | Arquivo | Peças | Tempo | PETG | Diferença |
|---|---|---|---|---|---|
| 1 | `3mf/Mesa1_Sump.3mf` | Sump (185 × 91 × 80 mm) | ~6h05 | ~180 g | suporte em árvore, só na mesa e só onde precisa (garras, bica, dobradiça) |
| 2 | `3mf/Mesa2_Demais_Pecas.3mf` | Tampa e capa (viradas), cesto, tubo do airlift (deitado), filtro | ~4h15 | ~135 g | — |
| 3 | `3mf/Mesa3_Bomba_Magnetica.3mf` | Tubo de sucção (deitado), base, rotor, tampa da voluta, disco e suporte do motor, 3 calços, gabarito do pino, 5 buchas | ~2h37 | ~67 g | **pausa em Z 5 mm** para pôr os ímãs no rotor |
| extra | `3mf/Extra_Acople_Mangueira.3mf` | Torre do motor, luva do motor, luva do eixo (motor em cima, ligado ao rotor por mangueira) | ~1h02 | ~20 g | — |

O sump fica sozinho porque só ele precisa de suporte. Com a bomba magnética, o tubo do airlift da Mesa 2 não é usado
(o filtro é o mesmo).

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

## Bomba com acoplamento magnético
O fundo do sump (2,5 mm) fica **sem furo**: o motor fica seco embaixo dele e gira um disco com 2 ímãs; dentro d'água,
o rotor tem outros 2 ímãs **fechados no plástico** e acompanha o disco através do fundo. Não há eixo atravessando a
água nem vedação, e motor e rotor não precisam ficar alinhados (o que derrubou as 3 versões de eixo direto).

- **Caminho da água:** filtro no pé do tubo (dentro do aquário) → tubo de sucção por cima do vidro e da parede do
  sump → encaixe na tampa da voluta (sob a água) → duto até o olho do rotor → rotor → janela da carcaça → compartimento
  da esquerda → por baixo da 1ª divisória → cesto → por cima da 2ª → bica.
- **Rotor:** Ø34, 6 pás retas de 9 mm (gira para os dois lados; se a vazão sair fraca, inverta os fios do motor).
  Gira num **ferrolho de conector SC** (cerâmica Ø2,5 × 8, metal Ø3 × 4,5), colado com epóxi num furo Ø3,8 da base.
  O furo do rotor fica numa **bucha** trocável (5 impressas, furo 2,7 a 3,1: use a que gira solta com menos balanço).
  Apoia **só na ponta da cerâmica**, por um toquinho de raio de bicicleta de inox (Ø2 × 3 mm, ponta lixada reta) colado
  no fundo da bucha. Os ímãs puxam o rotor para baixo; cerâmica contra inox, molhado, não gasta como plástico.
  Folga: 1 mm embaixo, 1,4 mm em cima das pás e 0,8 mm em volta do pino.
- **Ímãs:** 4 pedaços de ímã de HD de ~10 × 10 × 4 mm (bolsos de 10,4 × 10,4). Vão entre os ímãs: 5,8 mm sem calço.
- **Suporte do motor:** encosta por baixo no fundo do sump e é segurado lá pela própria atração dos ímãs. Os
  **calços** (1, 1 e 2 mm) entre o motor e o apoio abaixam o motor e aumentam o vão até 4 mm a mais: use o maior vão
  em que o rotor ainda parte sem escapar. Menos força = menos carga no apoio e na bucha do motor.
- **Falta de luz:** o sump escoa pelo tubo até o nível do aquário (~290 mL, o aquário sobe ~9 mm). O encaixe do tubo
  na tampa fica abaixo desse nível (Z −24,9) e o tubo continua cheio; ao voltar, a bomba suga de novo sozinha.
- **Sucção:** acima da água ela trabalha em vácuo, então o tubo tem parede de 2 mm em volta do canal (6 × 6) para não
  entrar ar.

**Montagem da bomba:**

![Montagem em 8 passos](montagem_bomba.png)

1. **Polaridade (antes de imprimir):** junte os ímãs em 2 pilhas de 2 (eles se atraem). Em cada pilha, marque com
   caneta a face de cima de cada ímã ("C"). O de baixo vai no disco do motor e o de cima no rotor. Encoste as faces
   C dos dois ímãs de baixo: têm que se **atrair** (polos opostos). Se repelirem, vire uma pilha inteira e remarque.
2. **Na pausa (Z 5 mm):** ponha os 2 ímãs de cima nos bolsos do rotor com a face C **para cima**, uma gota de
   superbonder, e continue a impressão na tela da impressora.
3. **Disco do motor:** ímãs de baixo nos bolsos com a face C para fora (do lado que fica virado para o fundo do sump),
   colados; o disco vai no latão do motor com epóxi.
4. **Rotor:** escolha a bucha no ferrolho, cole o toquinho no fundo dela e cole a bucha no rotor **por baixo** (o cone
   encosta no cone do rotor; os ímãs só apertam mais).
5. **Pino:** base em mesa plana que não seja de ferro, um pouco de epóxi no furo e o ferrolho até o fundo, sem força.
   Ponha o **gabarito** (anel) na base e o rotor dentro dele: ele segura o pino reto. Depois de curar, tire o anel.
6. Base no fundo do compartimento da esquerda, rotor no ferrolho, tampa por cima (o duto aponta para a parede da
   divisória). Encha o tubo de sucção de água, tampe a ponta com o dedo e encaixe no soquete da tampa debaixo d'água.
7. Motor no suporte (sem calço) e o suporte encostado embaixo do sump, sob o rotor: os ímãs centralizam sozinhos.
   Ligue (~3,3 V); depois teste com calços para achar o maior vão que ainda parte.

## Bomba com acople por mangueira (motor em cima)
A bomba magnética funcionou 2 minutos e travou: os ímãs puxam o rotor e o eixo do motor com 0,5 a 1,5 kg, o rotor
tomba sobre o pino de um ponto e a bucha gasta. Esta versão tira os ímãs e **não precisa reimprimir o sump nem a
bomba**: base, rotor, tampa da voluta e tubo de sucção são os mesmos.

- **Eixo:** raio de bicicleta inox Ø2 × 53 mm, colado numa bucha reserva no lugar do toquinho. A ponta (lixada reta)
  apoia na cerâmica do ferrolho como o toquinho; o raio sobe pelo olho do rotor e sai por um furo Ø3 no centro do
  teto do duto da tampa (debaixo d'água: no máximo entra um pouco de água do próprio sump, sem ar).
- **Mangueira:** ~13 mm da mangueira de silicone da bomba de ar, ligando duas **luvas Ø7** (a mangueira prende bem em
  Ø6–7, como na espiga do airlift; no latão Ø5 ela fica solta). Luva do motor colada no latão (furo Ø5,2, epóxi);
  luva do eixo colada na ponta do raio (furo Ø2,2). Ficam ~3 mm de mangueira livre entre as luvas: é ali que ela
  dobra e absorve o desalinhamento e os pulsos do motor, que derrubaram a v3 rígida (lâmina batendo no rasgo).
- **Motor:** seco, em cima, no **mesmo adaptador** da primeira bomba (3 parafusos M3). A **torre nova** apoia na tampa
  da voluta: o colar abraça o duto redondo (0,25 mm de folga) e a porta encaixa no duto reto, então ela centra e não
  gira. Tudo subiu 2 mm em relação à primeira bomba para a mangueira ficar 3 mm acima da água (B6); sobram 3 mm entre
  os terminais do motor e o teto da capa.

**Montagem** (as luvas Ø7 não passam no furo Ø6,1 do adaptador nem no furo Ø3 da tampa: a ordem importa):

![Montagem do acople em 6 passos](montagem_acople.png)

1. Tire o disco dos ímãs do latão (água quente amolece a cola; ou corte o disco). Ponha o motor no adaptador e só
   depois cole a luva do motor no latão com epóxi, rente à ponta.
2. Numa **bucha reserva**, fure a tampinha de 0,8 mm do topo com broca de 2 mm. Cole o raio (53 mm, ponta lixada reta)
   passando pela bucha, com 0,5 mm de ponta para fora embaixo (igual ao toquinho).
3. Fure o centro do teto do duto da tampa da voluta com broca de 3 mm. Bucha no rotor por baixo, como antes; base,
   rotor e tampa no lugar, com o raio saindo pelo furo.
4. Só agora cole a luva do eixo na ponta do raio. Ponha ~13 mm de mangueira nela (ponta em água quente).
5. Torre por cima, com a porta encaixada no duto; adaptador com o motor parafusado na torre (3 × M3): a luva do motor
   entra na mangueira (as duas luvas têm chanfro de entrada).
6. Ligue em ~3 V. O rotor fica preso na altura pela mangueira; se ele subir com a água, empurre a mangueira um pouco
   mais na luva do motor.

## Como funciona o airlift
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
- `stl/M3_*` — bomba magnética. O rotor tem pausa em Z 5 mm (já gravada na `Mesa3`).
- `fusion/Sump_Pendurado_Bomba.step` — geometria de todas as peças, inclusive as da bomba antiga (sem histórico).
