# Água, ar e bombas: regras testadas

Vieram do projeto `exemplos/sump-pendurado` (bico 0,4, camada 0,2, PETG).

| Situação | Regra |
|---|---|
| Sede de válvula ou superfície que precisa vedar | imprima com a face de vedação **para cima** (topo + ironing), nunca como parede: linhas de camada viram canais de vazamento |
| Bomba d'água impressa movida por motor DC | **evitar acoplamento rígido nas duas pontas** com várias peças impressas entre motor e rotor: rotor colado no motor (60 mm em balanço) raspou; eixo fixo (raio de bicicleta) + lâmina em rasgo com 0,5 mm de folga parou embaixo mas bateu em cima (o torque do motor DC pulsa) e queimou o motor. Para vazão baixa (aquário pequeno), **airlift**: tubo impresso com canal de ar na parede e bomba de ar USB; ar entrando com submersão ≥ 0,6 da altura total; bolha grande, sem pedra porosa; boca de saída ≥ 3 mm abaixo d'água e uma chaminé de respiro para o ar (com a boca 3 mm acima d'água as bolhas estouravam e respingavam para fora). Se precisar de rotor: **acoplamento magnético através de parede inteira** (motor seco do outro lado, sem furo nem vedação; desalinhamento de 1 mm não importa) |
| Rotor puxado por ímã | a atração (pedaços de ímã de HD 10 × 10 × 4 a ~5 mm: ~0,5–1,5 kg) vira carga no apoio: **duro contra duro** (ferrolho de conector SC de zircônia Ø2,5 + toquinho de inox), nunca ponta em plástico; ≥ 0,35 mm de folga para o resto; vão ajustável por calços (o menor puxão que ainda parte) |
| Pino de apoio de rotor | piso inteiriço em volta (braços finos balançam); furo cego com 0,3 mm por lado + epóxi e **gabarito** que segura a ponta: pino forçado em furo cego estufa o fundo |
| Ímã dentro de peça que vai na água | bolso fechado: 0,2 mm mais alto que o ímã e **pausa** antes da camada que fecha (`orca_projeto.py --pausa Z`); ímã quebrado tem neodímio exposto e enferruja |
| Canal fechado dentro da parede (ar ou água que precisa vedar) | ≥ 2 mm em volta, **inclusive no lado que vira o topo da peça**: com 1,2 mm o topo da nervura do airlift (última camada do tubo deitado) saiu poroso e vazou ar |
| Espiga de mangueira | copie a medida de uma peça que já vedou com a mesma mangueira. Nível 5/16" (furo ~8): corpo Ø8,2, anéis em rampa Ø9,0 → Ø8,2 em 1,5 mm, furo Ø6 (testado). Encaixe com a ponta em água quente |
| Bomba fora do reservatório (sifão) | nenhuma junta acima da água (puxa ar e perde a escorva); tubo rígido com encaixe abaixo do nível mínimo + válvula de pé (disco de borracha solto em câmara) |
