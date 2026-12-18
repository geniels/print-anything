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
   `BED_MESH_PROFILE LOAD=default`. Isso exige uma malha salva com esse nome.
5. Comando para a impressora só com o OK do usuário, com ela parada e ele ao lado. Ler o estado dela é livre.
