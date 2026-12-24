# Defeito na peça impressa: como diagnosticar
1. **Leia o G-code antes de mudar configuração.** Compare camada a camada velocidade, ventoinha, aceleração,
   tipo de linha e ângulo do preenchimento. Se a altura ou a região do defeito não muda nada no G-code, o problema
   é a máquina.
2. Ondulação na 1ª camada **só numa região**, com G-code igual nas regiões: o bico está baixo ali. Leia a malha na
   impressora (Klipper/Moonraker, só leitura: `GET http://<ip>:7125/printer/objects/query?bed_mesh`) e ajuste um
   plano. A inclinação a malha compensa (1,2 mm não fez diferença). Um desvio local de ~0,06 mm entre dois pontos de
   uma malha 5 × 5 (52 mm entre pontos) ondulou. Solução: medir uma vez com
   `BED_MESH_CALIBRATE PROBE_COUNT=9,9 ALGORITHM=bicubic` (lagrange aceita até 6 por lado) e salvar com `SAVE_CONFIG`.
   Os 9 × 9 ainda estão sem impressão de confirmação.
3. O log da impressora (`/server/gcode_store`) mostra erros que o usuário não viu (ex.: "BLTouch failed to deploy").
   O pino do sensor agarrando pode errar um ponto da malha.
4. Para não calibrar antes de cada impressão: no G-code inicial, troque `BED_MESH_CALIBRATE` por
   `BED_MESH_PROFILE LOAD=<nome>`, com uma malha salva com **outro nome que não `default`**
   (`BED_MESH_PROFILE SAVE=malha9` e depois `SAVE_CONFIG`). Veja o item 6.
5. Comando para a impressora só com o OK do usuário, com ela parada e ele ao lado. Ler o estado dela é livre.
6. **Ender-3 V3 KE: a tela calibra sozinha antes de algumas impressões.** Não vem do G-code: dois arquivos com o
   início idêntico, um calibrou e o outro não. O programa da tela chama `PRINT_CALIBRATION` (→
   `CX_PRINT_LEVELING_CALIBRATION` em `gcode_macro.cfg`). São ~5 min: o bico encosta na mesa (sensor de pressão)
   para medir o `z_offset`, depois uma malha 5 × 5, e grava os dois (malha em `default`). No log começa com
   "Unknown command:WAIT_TEMP_END". Não segue regra fixa: rodou uma vez em 09/12 e em 18/12, e nas 5 impressões
   de 21/12, sem reinício entre elas. Ela apagou uma malha 9 × 9 salva em `default`, e o `z_offset` que mede varia
   de 2,15 a 2,26, enquanto o ajuste do usuário na 1ª camada ficou sempre em 2,25–2,27. Antes de culpar o G-code,
   procure no `klippy.log` (`/server/files/logs/klippy.log`) por `PRTOUCH` e `CXSAVE_CONFIG`.
   **Gatilho e teste:** enviado pelo Orca com "Enviar e imprimir" (host Creality Print), ela calibrou sempre;
   iniciado pela tela com a caixa "calibrar" desmarcada, começou na hora. Teste na mesma mesa: com o valor dela
   (2,224) a 1ª camada saiu com frestas pontilhadas entre o contorno e o preenchimento (bico alto); com o ajuste do
   usuário (2,269) ficou fechada. Diferença de 0,045 mm. Para não calibrar sem mexer na impressora: no Orca use só
   "Enviar" e inicie pela tela com a caixa desmarcada. Para desligar de vez: o corpo de `PRINT_CALIBRATION` no
   `gcode_macro.cfg` (com cópia antes; ainda não testado). Na janela de envio do Orca 2.4.1 há "Calibrate before
   printing", mas pelo código ela só vale para impressoras com CFS.
7. `z_offset` do `[bltouch]` no Klipper: **valor maior = bico mais perto da mesa**. A malha é medida pelo sensor e
   não depende do `z_offset`: dá para ajustar o `z_offset` depois, na 1ª camada, sem refazer a malha. O valor só vale para
   a posição atual do sensor: reencaixado, foi de 2,269 para 2,439. Não reaproveite número antigo.
8. **Peça soltou da mesa:** ache o momento e descarte causas antes de mudar algo, só com leitura.
   - Hora e estado: `/server/history/list`. No `klippy.log`, "Exiting SD card print (position N)" dá o byte do G-code onde
     parou; conte os `;LAYER_CHANGE` até ali para saber a camada, e o último `; printing object` diz a peça.
   - Temperatura real da mesa e do bico: linhas `Stats` do mesmo log.
   - Altura do bico: some o `z_offset` carregado e o ajuste ao vivo. O log pode mostrar 2,154 enquanto o valor em uso é
     2,269, porque `homing_origin` Z estava em −0,1155 (o `printer.cfg` já tinha o novo, sem reiniciar).
     Cada toque no ajuste da tela vira uma linha `bltouch: z_offset: ...` com hora: procure por ela antes de repetir um valor
     anotado, porque o usuário pode ter ajustado na 1ª camada (2,439 anotado, 2,429 em uso).
   - O log do dia passa a `klippy.log.AAAA-MM-DD` depois de reiniciar e tem ~30 MB: baixe em partes (`curl -r`) e confira o
     tamanho, porque um download cortado parece um log sem a impressão.
   - Compare com uma impressão que segurou: se mesa, bico e ventoinha são iguais, olhe a área e a largura do apoio.
   - O log não mostra mesa suja nem qual peça soltou primeiro: pergunte e peça foto.
9. **Sensor soltou e o bico bateu na mesa** (KE com CR-Touch; sequência que funcionou, ~1 h). Um passo por vez, cada um com o
   OK do usuário, que fica ao lado com a mão no botão de desligar. Antes de tudo, copie o `printer.cfg`.
   1. Usuário, com ela desligada: sensor firme e no ângulo certo, pino reto, bico e chapa sem marca, barra do X nivelada.
      Até terminar, nada de home, nivelamento pela tela ou impressão.
   2. Pino, sem mover nada: `BLTOUCH_DEBUG COMMAND=pin_down` / `pin_up`, 3 vezes. A impressora responde "ok" mesmo se o pino
      não descer: só o usuário confirma.
   3. Toque: `pin_down`, `BLTOUCH_DEBUG COMMAND=touch_mode` e `QUERY_PROBE` repetido enquanto o usuário empurra o pino com o
      dedo. Tem de dar `TRIGGERED`; é esse sinal que para o bico. Falhou no 2 ou no 3: troque o sensor.
   4. `G28` e `PROBE_ACCURACY SAMPLES=10` no centro. Deu 0,015 mm de variação; acima de ~0,02, pare e procure folga. Leia a
      rotina `homing_override` antes de prometer que nada aquece ou se mexe.
   5. Mesa a 78 °C por 5 min, `G28`, `BED_MESH_CALIBRATE PROBE_COUNT=9,9 ALGORITHM=bicubic` (menos de 3 min). **Compare com a
      malha antiga antes de salvar:** tire o plano das duas. Desenho igual com inclinação diferente = a barra do X se mexeu,
      e a malha compensa; ponto isolado fora dos vizinhos = refaça.
   6. `BED_MESH_PROFILE SAVE=malha9` e `SAVE_CONFIG`. A malha vai também para `default`, que o home da KE carrega.
   7. Altura com papel (~0,1 mm a folha), frio e bico limpo. **Confira em que Z o bico está:** o ajuste pela tela refaz o
      home e para em Z = 0, não na altura em que você o deixou. Serve só para não raspar.
   8. Ajuste fino na 1ª camada: 5 quadrados de 30 × 30 × 0,2 mm, no centro e nos cantos, com o perfil da peça real (4 min).
      Comece alto e desça de 0,01 a 0,02 mm. Canto diferente dos outros = malha, não altura.
   9. Leia de novo o `printer.cfg`: `z_offset` e malhas gravados. Ressonância, só se correia ou cabeçote afrouxou; PID e fluxo não.
   Aviso que veio antes: pino agarrando e "BLTouch failed to deploy" por 5 dias. Trate isso como troca de sensor, não como
   algo a contornar cutucando o pino.
