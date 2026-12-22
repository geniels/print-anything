# Topo à mostra e duas cores sem trocador automático
Resultados de um chaveiro de 80 × 45 mm em PETG na Ender-3 V3 KE (frente para cima, ao contrário do letreiro).

1. **Duas cores com um bico só:** base numa cor e o desenho em relevo de 2–3 camadas (0,4–0,6 mm) na outra. Relevo
   baixo não fica destoante. Troca com `M600` antes da camada que termina na altura da cor nova: no .3mf,
   `Metadata/custom_gcode_per_layer.xml` com `type="4"` e `extra="M600"`. A impressora pausou e voltou certo.
2. **Topo áspero e ondulado com o padrão do processo da KE** (topo 250 mm/s, sólido interno 300): o branco saiu
   rugoso, e embaixo da última camada havia uma ponte interna sobre preenchimento esparso. Para topo à mostra em peça
   pequena: peça toda sólida (`top_shell_layers` alto), topo 50 mm/s, sólido 80, paredes 40/60, `only_one_wall_top=1`
   e ironing (`ironing_type=top`, 30 mm/s, espaçamento 0,1, vazão 15%). Ainda sem foto de confirmação.
3. Ironing só serve para face **para cima**. Letreiro com a frente virada para a mesa não precisa.
4. Placa de teste com um valor por peça: no .3mf, `Metadata/model_settings.config`, ponha
   `<metadata key="ironing_flow" value="12%"/>` dentro do `<object>` de cada peça. A CLI do Orca respeita.
   A vazão real do ironing sai multiplicada pela vazão do filamento (ex.: 15% × 0,95).
5. Fotos do celular em HEIC: converta com `ffmpeg -i foto.heic foto.png` e só depois reduza. Filtro de escala
   direto no HEIC falha (a imagem vem em blocos).
