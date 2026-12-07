# Requisitos do sump pendurado

Toda mudança é conferida contra a lista **inteira**, não só contra o problema que ela resolve.
Cada requisito diz de onde veio, para ninguém tirar sem saber por que ele existe.

## Conferidos por script (rodar antes de exportar)
- `conferir.py` no Fusion: R1 a R6 e B1 a B6.
- `gerar_mesas.py`: R7, no gcode fatiado.

| # | Requisito | Por quê (o que aconteceu) |
|---|---|---|
| R1 | Parede ≥ 2 mm em volta do canal de ar | com 1,2 mm o topo da nervura (última camada do tubo deitado) saiu poroso e vazou ar |
| R2 | Boca da perna do sump ≥ 3 mm abaixo da água do sump | com a boca 3 mm acima d'água as bolhas estouravam na saída e as gotas saíam pelo rasgo da capa |
| R3 | Respiro do ar ≥ 5 mm acima do topo do rasgo da capa, janela virada para a frente | o ar precisa sair em algum lugar quando a boca fica submersa; longe do rasgo, as gotas caem dentro do sump |
| R4 | Submersão do airlift ≥ 0,6 | abaixo disso o airlift rende pouco |
| R5 | Nenhuma peça montada invade outra (exceto as costelas de pressão da capa, de propósito) | — |
| R6 | Cada peça cabe na mesa de 220 mm com brim de 5 mm | — |
| B1 | Sucção: parede ≥ 2 mm em volta do canal acima da água | acima da água ela trabalha em vácuo: parede porosa puxa ar e a bomba perde a escorva |
| B2 | Sucção: encaixe tubo/tampa abaixo da água com a bomba parada (Z ≤ −23) | lá a pressão dentro é positiva e não entra ar; antes, uma junta acima d'água puxava ar e a bomba não voltava depois de falta de luz |
| B3 | Rotor com ≥ 0,7 mm de folga para a base e a tampa: só apoia no ferrolho | com 0,4 mm o rotor raspou e o usuário cortou 2 mm das pás |
| B4 | Vão entre os ímãs sem calço ≤ 6 mm | mais que isso os pedaços de HD podem não arrastar o rotor na partida |
| B5 | Base com piso inteiro em volta do pino; furo do ferrolho ≥ 3,7 mm (entra sem força, colado com gabarito) | com 3 braços de 1,2 mm o pino balançava e o rotor raspava; forçar o ferrolho no furo Ø3,2 estufou o fundo e a base não assentou |
| B6 | Acople por mangueira: mangueira ≥ 2 mm acima da água do sump | girando na água ela espirra dentro da torre, em direção ao motor (motor molhado queimou antes) |
| R7 | Vazão do bico ≤ 12 mm³/s no PETG | o perfil da Creality deixava 28; o preenchimento sólido saía a 23 mm³/s e a parede fina ficava porosa |

## Conferidos à mão (quando a peça for mexida)
| # | Requisito | Por quê |
|---|---|---|
| M1 | 0,2 mm de folga por lado entre peças impressas que encaixam (filtro e extensão no tubo, tubo no rasgo da capa) | com 0,1 mm só entrou lixando e a parede quebrou |
| M2 | A espiga de ar fica acima da água do aquário | sem isso a água volta para a bomba de ar quando ela desliga |
| M3 | A ponte do tubo fica acima das duas águas (sem sifão) | volta a funcionar sozinho depois de falta de luz |
| M4 | Furo que começa na mesa tem chanfro de 0,5 mm a 45° | a 1ª camada esmagada fechava o furo |
| M5 | Nada em balanço: piso, bocal e barras com chanfro de 45° por baixo | fios soltos no bocal do filtro e no piso do cesto |
| M6 | Garras para vidro de 3 mm, aba de 3 mm com raiz R1 | conta de esforço no README |
| M7 | Filtro perto do fundo sem encostar no cascalho: 14 mm acima do vidro no aquário de 17,5; ~16 mm acima de 30 mm de cascalho no de 40 | a 24 mm do vidro o usuário achou longe do fundo |
| M8 | A tampa abre até 100° sem bater (`teste_dobradica`) | — |
| M9 | Nada dentro da água preso ao motor por eixo: só por ímã através de parede inteira | a bomba de eixo direto trepidou em 3 versões e queimou um motor |
| M10 | Apoio do rotor duro contra duro (cerâmica do ferrolho × inox), nunca ponta em plástico | a atração dos ímãs (~0,5–1,5 kg) afundaria a ponta no PETG |
| M11 | Ímãs que vão na água fechados no plástico (pausa na impressão) | ímã de HD quebrado tem o neodímio exposto e enferruja |
| M12 | Os 2 ímãs do disco com polos opostos para cima, e cada ímã do rotor atraindo o seu | ver Montagem no README |

## Testes de cada peça antes de montar
1. **Tubo, vedação do ar.** Ponha o tubo inteiro dentro de um balde com água e ligue a bomba de ar na espiga. As bolhas só podem sair pelas bocas do tubo, nunca pela nervura.
2. **Tubo no aquário, sem a capa.** Ligue por 10 min. A água tem que cair calma na perna do sump, e o ar sai pela janela da chaminé, virado para a frente. Depois ponha a capa e confira que a parede de fora dela fica seca.
3. **Falta de luz.** Desligue a bomba de ar por 1 min e ligue de novo. Tem que voltar sozinho.
4. **Aquário de 40 cm.** Encaixe a extensão até o fim e confira que o filtro não encosta no cascalho.
5. **Bomba magnética, antes de imprimir:** um ímã dentro do sump vazio e outro por baixo com ~3 mm de papelão: o de dentro acompanha. (Feito: os 4 passaram.)
6. **Bomba magnética, na água:** sem calço, ligue e veja o rotor partir; vá pondo calços até ele escapar na partida e volte 1 mm. Desligue 1 min e ligue: tem que voltar a bombear sozinha.
