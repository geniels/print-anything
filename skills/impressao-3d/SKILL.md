---
name: impressao-3d
description: Projeta peças para impressão 3D FDM no Fusion 360 (via MCP execute_code) e prepara a impressão no OrcaSlicer. Use quando o pedido for modelar ou ajustar uma peça para imprimir, revisar se uma peça imprime sem suporte ou aguenta esforço, gerar projeto .3mf do Orca com as configurações, ou tirar dúvidas de PETG, empenamento e suporte.
---

# Impressão 3D: do projeto à mesa

Fluxo: **medir → modelar → conferir → exportar já virado → projeto .3mf → auditar no Orca → imprimir**.

**Onde estão os scripts:** na pasta `scripts/` da raiz do plugin, dois níveis acima da pasta desta skill
(`<pasta da skill>/../../scripts/`). Abaixo, `scripts/...` significa esse caminho; use-o absoluto ao rodar.
Exemplos completos: `<pasta da skill>/../../exemplos/`.
Cada etapa tem uma conferência; não pule nenhuma, porque cada uma pegou um erro real.

## 1. Antes de modelar
- **Olhe as fotos de novo antes de perguntar.** Perguntar o que já está na foto irrita e atrasa.
- Peça medidas de paquímetro e fotos com régua. Não chute dimensão que define encaixe.
- **Fixe uma referência** (ex.: Z = 0 na face de cima da placa principal) e peça as medidas "para cima" e "para baixo"
  dela. Frases como "sobe 2 mm acima de" são lidas de jeitos diferentes.
- Desenhe em ASCII as cotas que precisa (A, B, C...) quando o pedido for ambíguo; o usuário responde com números.
- Pergunte a **forma real** do que vai ser encaixado ou segurado (redonda? cantos cortados? componentes saltando?),
  não só largura × altura.
- Ao entregar, liste as suposições que fez; o usuário confere antes de imprimir.
- **Registre a intenção** de cada encaixe e fixação nas notas do projeto (README ao lado dos arquivos): "eixo colado
  com epóxi", "motor por pressão + cola quente", "3 × M3 no furo-guia". Sem isso, uma conferência depois lê folga
  proposital como erro.
- Defina com o usuário: onde a peça fica (sol? água? calor?), como fixa, como fecha, e o que precisa sair para limpeza.
- Decida a **orientação de impressão já no projeto**. Ela muda o desenho (o que vira ponte, o que vira balanço).

## 2. Regras de projeto (bico 0,4, camada 0,2)
| Situação | Regra |
|---|---|
| Encaixe em peça rígida **bem medida** (outra impressa, placa, motor medido) | 0,2 mm de folga por lado |
| Encaixe deslizante entre **duas peças impressas** (tubo em soquete, bocal) | 0,2 mm por lado e parede ≥ 2 mm em volta; 0,1 por lado travou e precisou lixar, e a parede de 1,5 mm quebrou |
| Trava ou guia pequena que segura peça móvel (disco, mola, esfera) | canto **maciço** (triângulo preso nas paredes) com lábio a 45°, nunca coluna fina com dedo: coluna de 2 × 2 mm com dedo para dentro quebrou ao montar o disco |
| Furo de giro justo (pino medido) | não nasça de teto plano (a 1ª volta cai e fecha o furo: Ø2,9 não entrou em Ø2,5); entrada em cone e bucha separada em 5 medidas (+0,2 a +0,6), o usuário escolhe |
| Piso vazado sobre costelas (cesto, grelha) | barra mais larga que a costela embaixo = balanço dos dois lados; 2 mm em barra de 76 mm curvou, o bico arrastou e fez um ninho de fios (2 vezes no mesmo ponto). Chanfro 45° da costela até a barra |
| Degrau por dentro de peça oca (bocal sobre gaiola, soquete sobre canal) | a parede de cima precisa apoiar na de baixo: funil a 45° ou preencher até a mesa; confira com `stl_balancos.py` antes de gerar a mesa |
| Água, ar, bomba, rotor, ímã, mangueira, vedação | regras testadas em [agua-e-bombas.md](agua-e-bombas.md): leia antes de projetar |
| Encaixe em medida que **varia ou não foi confirmada** (vidro, motor ainda sem medir) | 0,5 mm por lado |
| Furo para colar eixo com epóxi | +0,1 mm por lado sobre o eixo (ex.: eixo Ø2,0 → furo Ø2,2) |
| Acoplar peça no eixo de motor reaproveitado | use a bucha/polia que já vem no eixo se for centrada (mais área de cola); parte fora de centro: corte e ligue o motor para ver se a vibração sumiu |
| Peça girando em balanço (rotor pendurado no motor) | gabarito de colagem dividido ao meio que centra o motor e a peça, com batente na altura de trabalho; cura em pé |
| Pino de filamento 1,75 mm (dobradiça) | furo Ø2,1 |
| Balanço | até 45° sem suporte; mais que isso, chanfro a 45° ou ponte |
| Ponte (vão reto, preso nas duas pontas) | até ~20 mm em PETG sem problema |
| Topo de janela/rasgo em parede vertical | em ponta (≥50°) em vez de reto; rasgo **vertical** em vez de horizontal |
| Degrau saliente para baixo | ≤1,5 mm imprime; prefira rampa de 45° |
| Haste ou eixo alto e fino | altura ÷ diâmetro até ~6 imprime firme; acima balança: engrosse (eixo do rotor Ø7 → Ø10) ou ligue as hastes com tubo/anel com janelas |
| Placa horizontal entre hastes | não imprime no ar; use parede vertical ligando as hastes |
| Disco largo sobre coluna estreita | saia (cilindro) por baixo com janelas para água/ar |
| Borda que toca a mesa | chanfro 0,8–1 mm (pé de elefante), não raio; em traço fino ele come o apoio: deixe ≥ 5 mm na mesa ou use brim |
| Furo que nasce na mesa (eixo, pino) | chanfro 0,5 mm a 45° na boca: a 1ª camada esmagada estreitou e entortou a boca de um furo Ø2,2 e o eixo não ficou no centro |
| Cantos verticais externos | raio R3, igual em peças que encostam (ficam com uma linha só) |
| Parafuso M3 no plástico | furo-guia Ø2,5; rosca ≥ 6 mm (2×d); passante Ø3,4; ressalto ≥ R4 |
| Inserto M3 de cravar a quente | furo Ø4,0–4,2, parede ≥ 2 mm em volta |
| Canto que segura carga | raio na raiz (R1 já reduz muito o pico), mais largura e espessura |
| Peça com água / que segura rosca | 4 paredes, 5 camadas de topo e fundo |
| PETG em peça que veda (Ender-3 V3 KE) | vazão máxima de 12 mm³/s (`filament_max_volumetric_speed`): o perfil da Creality deixa 28, e o preenchimento sólido a 23 mm³/s saiu poroso |
| Segurar placa ou peça | moldura que **copia o contorno real**, 0,2 mm de folga, aba de 1 mm; ranhura reta só para peça retangular |
| Tampa por pressão | lábio 1,2 mm × 1,5 mm, 0,2 mm de folga por lado (encaixou de primeira) + pé de elefante 0,15 |
| Recorte de conector (USB etc.) | 0,4 mm de folga por lado; desloque conforme a assimetria medida |
| Janela de LED | furo Ø3 + pedaço de filamento transparente 1,75 mm como guia de luz |
| Fio soldado saindo da case | rasgo aberto por cima (o fio deita depois de soldado) + alívio de tração |
| Componente que esquenta | frestas de ventilação em cima dele |
| Dobradiça de tampa | o pino não define a altura: furo **oval na peça móvel**. Furo deitado cede 0,1–0,2 mm, e a alavanca multiplica (0,2 mm a 4 mm da borda → ~3 mm de fresta a 65 mm) |
| Capa/tampa que encaixa por cima | lábio de ≥5 mm dentro da parede com **costelas de pressão** (1 mm de largura, 0,3 mm de aperto, rampa de entrada); lábio de 1,5 mm com folga cai |

**Peça à mostra** (letreiro, decoração; resultados de um letreiro de letras soltas de 12 mm, PETG na Ender-3 V3 KE):
1. Face à mostra **virada para a mesa**: é a mais lisa. Gire 180° (não espelhe) e ponha o chanfro de 1–1,2 mm na
   borda dessa face; ele faz o papel do pé de elefante. A versão com a frente para cima saiu pior.
2. Laterais lisas: parede de fora 60 mm/s, de dentro 100, aceleração da de fora 2000, vazão máxima 12 mm³/s.
   Com o padrão do processo da KE (200/300 mm/s, vazão 28), saíram faixas horizontais irregulares; a 60 ficou uniforme.
3. Preenchimento baixo marca a parede: com 2 paredes e 5% crosshatch, cada letra teve uma linha diferente na lateral.
   O crosshatch muda de ângulo com a altura (ali entre 3–6 e 8,6–11 mm). Use **3 paredes e preenchimento retilíneo**,
   que tem ângulo fixo (+3 a 11 min por mesa; ainda sem impressão de confirmação).
4. `overhang_fan_speed` igual à ventoinha normal: a ponte interna que fecha as costas subia para 90% e deixou uma
   faixa brilhante perto do fundo.
5. Letras de texto: `SketchText` nativo do Fusion com a fonte instalada (`fontName`) e `OffsetFacesFeature` para
   engrossar. Com várias mesas, gere um gabarito de parede em PDF (folhas A4 com moldura tracejada) para alinhar.
6. Frente para cima (chaveiro) ou duas cores sem trocador: [topo-e-duas-cores.md](topo-e-duas-cores.md).
7. Frase ou texto copiado de uma foto (achar a fonte, tamanho, muitas letras por mesa): [letreiro-de-frase.md](letreiro-de-frase.md).

**Esforço:** faça a conta à mão quando houver carga (peso, alavanca, momento ÷ braço, σ = M / (b·t²/6)).
Para PETG entre camadas, mire em ≤ 1/10 de ~20 MPa se a carga for contínua e na água (fluência).

**Motor:** respeite a tensão nominal (FF-180 de 3,2 V em 5 V esquentou muito). Peça girando em balanço: teste sempre na água, nunca a seco.

**Material pelo ambiente:** bancada → PETG; dentro de carro ou no sol → ASA (PETG amolece perto de 80 °C).

**Eletrônica dentro da case:** antes de soldar, identifique os terminais no multímetro (continuidade com a carcaça
do conector = GND). Ligando direto em bateria/carro, fusível em linha (2–3 A para carregador USB) e atenção à polaridade.

**Primeiro teste:** imprima antes a peça rápida que testa o encaixe (ex.: a tampa) e só depois a grande.

**Montagem e manutenção:** para cada peça, pergunte "por onde ela entra?". Um rotor de Ø30 dentro de uma
câmara com furo de Ø10 é impossível de montar; divida a peça e prenda com parafusos. Liste o que sai para limpeza.

## 3. Conferências obrigatórias no Fusion
Use o **MCP oficial da Autodesk** (Fusion: Preferências → Geral → API → Fusion MCP Server; padrão
`http://127.0.0.1:27182/mcp`) com `scripts/fusion_helpers.py`. Unidades da API: **cm**.
- `fusion_mcp_execute` (featureType `script`): dentro de `def run(_context)`, `exec` dos auxiliares num dicionário e
  `print` do resultado (exemplo no topo do arquivo). Não capture exceções. Só inspeção: `readOnly: true`.
- `fusion_mcp_read`: `screenshot` (com `direction`: front, top, iso-top-right...) devolve a imagem direto;
  `apiDocumentation` antes de usar uma função da API que você não conhece bem; `activeCommand` mostra o que o
  usuário está fazendo no Fusion.
- `fusion_mcp_update`: `undo` / `redo` para desfazer um teste.
- Sem o oficial, um MCP comunitário com `execute_code` também serve: `exec(open(...).read())` direto.
- Se o cliente MCP do Claude Code der ECONNREFUSED com o Fusion escutando na 27182, com o OK do usuário para
  mexer no Fusion: chame o mesmo servidor por HTTP JSON-RPC (POST `initialize` → `notifications/initialized` →
  `tools/call`, cabeçalho `Mcp-Session-Id` da 1ª resposta, `Accept: application/json, text/event-stream`).
1. **Volume:** depois de cada operação, compare `vol(corpo)` com a conta à mão. Diferença = geometria errada.
2. **Interferência:** `interferencias()` com todas as peças do conjunto deve voltar vazia.
3. **Movimento:** dobradiças e tampas, `teste_dobradica()` de 0 ao ângulo pedido; ajuste o batente.
4. **Corte:** `dentro(corpo, x, y, z)` em pontos de uma linha mostra a seção real (encaixes, lábios).
5. **Fotos:** `screenshot` do MCP oficial (ou `foto()` dos auxiliares para escolher corpos e câmera) de cada mudança,
   em ~800 × 560 (custa metade dos tokens de 1200 × 850); olhe a imagem antes de dizer que ficou certo.

6. **Requisitos do conjunto:** projeto com várias peças tem um `REQUISITOS.md` (cada requisito com o porquê) e um
   script que confere os mensuráveis (exemplo: `exemplos/sump-pendurado/conferir.py`). Rode a lista **inteira** a cada
   mudança, não só o item mexido: mudança que resolve uma coisa e estraga outra aparece aqui, não na impressão.

Armadilhas da API:
- `setSymmetricExtent(valor, True)`: o valor é o comprimento **total**.
- Use `sketch.modelToSketchSpace` para pontos de esboço; os eixos do esboço não batem com os do modelo.
- Exportar STL de corpo **oculto** falha sem erro: deixe visível.
- Dividir corpo por plano pode gerar 3+ corpos (partes desconectadas); junte as que forem da mesma peça.
- Depois de chanfro/arredondamento, referências antigas de face ficam inválidas: busque de novo.
- Corpos temporários: `TemporaryBRepManager` + BaseFeature; para desfazer, `timeline.markerPosition` + `deleteAllAfterMarker`.
- Bibliotecas de aparência podem vir com nome traduzido (ex.: "Biblioteca de aparência do Fusion").

## 4. Exportar
- Exporte **já na posição de impressão** (`exportar_stl(corpo, caminho, girar_x=180)` para tampas/capas).
- Nome do arquivo com a mesa: `M1_...`, `M2_...`.
- Rode `python scripts/stl_balancos.py peca.stl` em peças com dúvida: mostra área no ar por altura.
  Grande e plana no meio = ponte/suporte; poucos mm² = degrau desprezível.

## 5. Projeto do Orca (.3mf)
**Menor número de mesas possível** (cama 220 × 220 × 245 na Ender-3 V3 KE): tente primeiro todas as peças numa mesa
e confira que todas foram fatiadas (`pecas_fatiadas` no resumo; o script avisa e sai com código 2 se faltou alguma).
Separe só quando não couber, quando as configurações precisarem ser diferentes (suporte numa peça, paredes ou
preenchimento diferentes) ou quando o usuário pedir. O risco de uma peça soltar e arruinar as outras é só uma nota
para o usuário, não motivo padrão para separar. Se juntar obrigar uma peça a usar configuração mais pesada (ex.: gabarito com
4 paredes em vez de 3), diga a diferença de tempo de impressão em uma linha. Já impresso e aprovado: não reimprima; gere mesa só com o que mudou.

```
python scripts/orca_projeto.py --impressora "<perfil>" --filamento "<perfil>" --processo "<perfil>" \
  --ajuste wall_loops=4 --ajuste-filamento hot_plate_temp=78 --mesa "High Temp Plate" \
  [--suporte] [--pausa 5] --nome-processo "Projeto X" --saida Mesa1.3mf M1_peca.stl
```
`--pausa Z` para antes da camada que termina em Z (pôr ímã, porca): grava o comando de pausa da impressora no G-code
e no projeto (`custom_gcode_per_layer.xml`), então continua lá se o usuário fatiar de novo.
O script resolve as armadilhas abaixo; se for gerar à mão, resolva todas:
- Perfil de usuário só tem diferenças: a CLI exige perfil completo (erro -5).
- Achatar a herança **dentro da marca**: `fdm_filament_pet` existe em ~30 pastas com valores diferentes.
- Manter `inherits` apontando para o perfil de sistema, senão "processo incompatível" (erro -17).
- Gravar `curr_bed_type` (ex.: "High Temp Plate"); sem isso vira "Cool Plate" e a mesa muda de temperatura.
- Preencher `different_settings_to_system` no .3mf; vazio, a interface volta tudo ao perfil de fábrica.
  Inclua também o ajuste que o perfil de sistema nem menciona (ex.: `internal_bridge_speed`): sem ele na lista, a
  interface pode voltá-lo ao padrão. Confira pelo tempo: se mudar ao clicar em Fatiar, algum ajuste não entrou.
- Confira no G-code: `M190 S<mesa>` e `M109 S<bico>` têm de bater com o pedido.
- Com essas correções, o .3mf foi validado na interface do Orca 2.4: abre com os valores certos e sem seta laranja.

1. O script fatia com `--arrange 1`, que pode **girar** a peça (o "p" girado encostou na borda da mesa). Peça que
   precisa ficar como foi exportada: no .3mf, ponha a transformação do item como identidade, centralize na mesa
   e fatie de novo com `--arrange 0 --slice 0 --export-3mf`.
2. Impressora do usuário sem pai de sistema (cópia com `inherits` vazio, ex.: para envio direto): o script não aceita.
   Gere com a de sistema e troque no .3mf: `printer_settings_id`, `inherits_group[-1] = ''`, `host_type`. Depois fatie
   de novo e refaça `different_settings_to_system` (impressora: `''`). Trocar a impressora no Orca volta o processo
   para o padrão e perde os ajustes.

Nunca grave perfis direto em `%APPDATA%\OrcaSlicer\user\<id>`: a sincronização na nuvem apaga.
Para o usuário importar um perfil: JSON com `"type"` em Arquivo → Importar → Importar configurações.

## 6. Auditoria pelo usuário (no Orca)
Para entregar já aberto: `orca_projeto.py ... --abrir` (gera e abre) ou `abrir_no_orca.py Mesa.3mf` (só abre).
O Orca abre com as peças na mesa e os perfis certos, mas **pede um clique em Fatiar** (o fatiamento salvo no
.3mf serve só para as estimativas). **Imprimir é sempre o usuário**, no botão do Orca, depois da auditoria:
nunca envie para a impressora daqui.
1. Abrir como **projeto**. 2. Conferir impressora, filamento e processo na barra de cima.
3. Na tela do filamento não pode haver seta laranja nos campos alterados (seta = difere do salvo).
4. Processo: paredes, preenchimento, brim, suporte. 5. Passar as camadas na visualização. 6. Fatiar de novo se mudou algo.
Alerta de suporte do fatiador: rode `stl_balancos.py` e explique cada região antes de mandar ignorar.
Nunca ponha suporte em cavidade fechada (entre pás de rotor, dentro de saia): não sai.
A barra de cima pode mostrar o nome do perfil pai (ex.: "0.20mm Standard") com os valores do projeto como
modificações: não clique em ↺; confira um valor alterado (ex.: Velocidade → Parede externa).

## 6b. Defeito na peça impressa
Antes de mudar configuração, ou se o sensor soltou, o bico bateu na mesa ou é preciso recalibrar, siga [defeitos-na-impressao.md](defeitos-na-impressao.md). Ele cobre: o G-code camada a
camada, a malha da mesa lida na impressora, o log do sensor, a calibração só uma vez e a que a tela
da Ender-3 V3 KE faz sozinha.

## 7. PETG sem empenar
Mesa 75–80 °C, ventoinha desligada nas 3 primeiras camadas e ≤50% depois, brim 5 mm por fora, primeira
camada 35 mm/s, cantos arredondados. Do lado do usuário: mesa limpa (detergente ou isopropílico), sem
corrente de ar, **cola bastão na PEI lisa** (PETG gruda demais e arranca a película), tirar a peça fria.
Acompanhar a primeira camada e os primeiros 10–15 min.
