# Frase em letras soltas a partir de uma foto
Resultados de uma frase de 4 linhas (43 letras, 50 peças soltas, 484 × 309 mm), projetada e fatiada para a Ender-3 V3 KE.
Itens marcados com (*) ainda não têm impressão de confirmação.

**Achar a fonte pela foto**
1. Não assuma que a frase usa a fonte do logo. Renderize o texto na fonte conhecida e compare `e`, `s`, `t`, `a`, `1` e o
   pingo do `i`: ali o `e` inclinado e o `s` quadrado do logo já descartaram a fonte.
2. Espaçamento e altura das letras **não decidem**: numa foto pequena, mais de 20 fontes ficaram a ~1 px de erro. O que decidiu
   foi renderizar cada candidata com a perspectiva da foto e comparar pixel a pixel (a certa deu 0,835; a segunda, 0,808).
   Depois confira no olho e peça o arquivo original da arte, se existir.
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
6. Confira a folga entre letras vizinhas (≥ 1,5 mm); pingo do `i` perto do `f` é o ponto crítico.

**Encaixar na mesa**
1. Encaixe pela silhueta, não pela caixa: 50 peças couberam em 2 mesas (pela caixa seriam 3), com 3 mm entre peças.
2. Gire só 0° ou 180°: as linhas da 1ª camada, que é a face à mostra, ficam na mesma direção em todas as letras.
3. Separe por linhas inteiras da frase quando couber; facilita a montagem.
4. O Orca rearruma as peças ao importar. Grave a posição no `transform` de cada `<item>` do `3D/3dmodel.model` e fatie com
   `--arrange 0`. Confira desenhando a 1ª camada do G-code: nº de manchas separadas = nº de peças, e letras espelhadas.

**Fiapos entre muitas peças pequenas (PETG):** secar o filamento primeiro; depois `filament_retraction_length` 0,8 mm (a KE
vem com 0,5) no filamento do projeto, +1 min por mesa (*). Baixar o bico só se isso não bastar, uma mudança por vez.
