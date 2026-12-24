# Frase em letras soltas a partir de uma foto
Resultados de uma frase de 4 linhas (43 letras, 50 peças soltas, 484 × 309 mm), projetada e fatiada para a Ender-3 V3 KE.
Itens marcados com (*) ainda não têm impressão de confirmação.

**Achar a fonte pela foto**
1. Não assuma que a frase usa a fonte do logo. Renderize o texto na fonte conhecida e compare `e`, `s`, `t`, `a`, `1` e o
   pingo do `i`: ali o `e` inclinado e o `s` quadrado do logo já descartaram a fonte.
2. Espaçamento e altura das letras **não decidem**: numa foto pequena, mais de 20 fontes ficaram a ~1 px de erro. Renderize
   cada candidata com a perspectiva da foto e compare pixel a pixel: `python scripts/comparar_fontes.py medidas.json
   pasta_com_fontes --previa comparacao.png` (o formato do `medidas.json` está no topo do script). Isso elimina a maioria,
   mas pode **empatar**: Mulish e Livvic ficaram em 0,834 e 0,837, contra 0,76 da Comfortaa. Diferença até 0,02 não
   escolhe; peça o arquivo original da arte ou uma foto de perto **antes de imprimir**.
3. O mesmo ajuste dá entrelinha, espaço entre letras e se as linhas têm o mesmo corpo. Não chute.

**Tamanho:** meça na foto a razão entre a letra nova e uma letra **já impressa**, em mais de uma foto (deu 61% e 59%), e
aplique ao tamanho real. Pergunte a espessura: letra menor pede menos (12 mm nas grandes, 8 mm na frase, a pedido do
usuário). De 12 para 8 mm o tempo e o peso caíram ~27%.

**Desenhar no Fusion sem instalar a fonte** (instalar exige reiniciar o Fusion):
1. Leia o contorno com `fontTools`: fonte variável → `instantiateVariableFont`; una as partes sobrepostas com
   `skia-pathops` (`simplify`); converta as curvas quadráticas em cúbicas, que é exato.
2. Desenhe com `sketchControlPointSplines.add(pontos, SplineDegreeThree)`, uma por trecho, reusando o ponto final da anterior.
   Com `isComputeDeferred = True`, 50 peças saem em segundos.
3. Escolha o perfil de cada letra pela área e pelo centro da caixa (os miolos também viram perfis) e confira o volume.
4. Deixe `espessura` e `chanfro` como parâmetros do usuário: mudar de 12 para 8 mm foi uma linha.
5. Chanfro da frente conforme o traço: 1,2 mm em traço de 11 mm ou mais; **0,6 mm em traço abaixo de 5 mm** (*).
   Com a frente na mesa, o chanfro sai do apoio: confira o traço que sobra (veja "Letras finas soltando da mesa").
6. Confira a folga entre letras vizinhas (≥ 1,5 mm); pingo do `i` perto do `f` é o ponto crítico.

**Encaixar na mesa**
1. Encaixe pela silhueta, não pela caixa: 50 peças couberam em 2 mesas (pela caixa seriam 3), com 3 mm entre peças:
   `python scripts/encaixar_mesa.py --saida pasta_nova pecas/*.stl` (grava `M1_*.stl`, `M2_*.stl` e `previa.png`).
2. Gire só 0° ou 180°: as linhas da 1ª camada, que é a face à mostra, ficam na mesma direção em todas as letras.
3. Separe por linhas inteiras da frase quando couber (rode o encaixe uma vez por grupo de linhas); facilita a montagem.
4. O Orca rearruma as peças ao importar. Gere cada mesa com `orca_projeto.py ... --manter-posicao --saida Mesa1.3mf
   pasta_nova/M1_*.stl`. Confira desenhando a 1ª camada do G-code: nº de manchas separadas = nº de peças, e letras espelhadas.
5. O Orca avisa "muito perto de outros, e colisões podem ser causadas": alarme falso com peças encaixadas. No modo "por
   camada" ele compara o contorno convexo (um elástico em volta da peça), não a distância real. Confirme
   `print_sequence = by layer` e a folga medida (aqui, 2,4 mm no pior par), e não use "Organizar", que desfaz o encaixe.

**Letras finas soltando da mesa** (aconteceu na 1ª tentativa: mesa de 27 peças, sem brim, parada na 6ª camada, a 1,2 mm)
1. Meça o apoio antes de fatiar: largura do traço − 2 × chanfro − 2 × compensação do pé de elefante. O traço fino de ~4,6 mm
   ficou com ~3,3 mm na mesa e perdeu 31 a 34% da área (pingos e acento, ~40%). As letras grandes, com ~10 mm de apoio e
   perda de 20 a 23%, seguraram com a mesma mesa, a mesma altura de bico e a mesma ventoinha.
2. Causa provável (*): apoio estreito + quase 300 viagens rápidas por camada entre as peças; uma borda levanta, o bico esbarra
   e solta a letra. Gordura na mesa não foi descartada.
3. O menor apoio que segurou até agora foi ~5,6 mm (pingo grande). Abaixo de ~5 mm, avise o usuário **antes** de imprimir e ofereça, do que mais segura para o que menos segura:
   brim de 3 mm (leva ~3 mm de apoio a ~9, mas é cortado na borda à mostra) ou tirar o chanfro do traço fino.
4. Se ele preferir sem brim e com chanfro: lavar a mesa com detergente, `initial_layer_infill_speed` 50 (o perfil da KE usa
   105) e `filament_z_hop` 0,4 (o padrão é 0,2). Custa 2 a 3 min por mesa. Resultado na 2ª tentativa, com a altura do bico
   também refeita: a mesa foi até o fim (40 camadas) e 24 de 27 peças seguraram; não dá para separar o efeito de cada mudança.
5. Soltaram só no fim os dois `i` sem pingo e o `r` finos: 165, 165 e 224 mm² de apoio, as 3 menores áreas entre as
   letras; de 311 mm² para cima, todas seguraram. Pingos e acento (30 a 97 mm²) também: são curtos. Liste a área de apoio
   das peças e trate como risco toda haste comprida abaixo de ~300 mm².
6. Causa provável de soltar no fim (*): fechar o topo. Num traço de ~5 mm, os trechos de preenchimento passam de 5 para até
   132 por camada, a 100–190 mm/s, com a peça já na altura toda. Desacelere os três, não só o último:
   `internal_bridge_speed` 60 (o de mais trechos), `internal_solid_infill_speed` 80, `top_surface_speed` 60, e
   `top_surface_acceleration` e `internal_solid_infill_acceleration` 2000. Custou 21 min em 3h29; falta imprimir (*).
7. Soltou nas últimas camadas? Com a frente na mesa, o topo aberto é o **verso**: olhe a frente antes de reimprimir.
   Pergunte também se soltou imprimindo ou com a mesa esfriando; no PETG, soltar ao esfriar é normal.

**Fiapos entre muitas peças pequenas (PETG):** secar o filamento primeiro; depois `filament_retraction_length` 0,8 mm (a KE
vem com 0,5) no filamento do projeto, +1 min por mesa (*). Baixar o bico só se isso não bastar, uma mudança por vez.
