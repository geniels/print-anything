# Exemplo: case para placa de carregador veicular

A placa de um carregador de isqueiro de carro (USB duplo empilhado) saiu do plugue e foi para a bancada.
Case de duas partes em PETG, 70 × 32 × 23,5 mm por fora, presa com fita dupla face.

![case fechada](imagens/case_fechada.png)

## A placa
- **Principal:** formato de T; a parte larga tem o bloco USB (14 × 13 mm visto de cima, topo 7 mm acima da placa).
- **Redonda (DL-C29b):** círculo de 27 mm com as partes de cima e de baixo cortadas (20 mm de altura), ~1 mm
  de espessura, perpendicular à principal. A principal passa por ela: **6 mm para cima e 13 mm para baixo**.
  O LED (SMD) fica no centro da redonda, 4 mm abaixo da principal, virado para fora.
- Referência do modelo: **Z = 0 é a face de cima da placa principal**.

## A case
- **Base:** fundo plano (fita dupla face), furo Ø3 do LED na frente, rasgo aberto por cima atrás para o fio de 12 V
  (solda o fio e deita no rasgo). A placa redonda fica numa **moldura com o formato dela**, 0,2 mm de folga e
  aba de 1 mm na frente e atrás; da metade para cima as laterais são retas para a placa descer na montagem.

  ![moldura](imagens/moldura_placa_redonda.png) ![base](imagens/base_aberta.png)
- **Tampa:** encaixe por pressão com lábio de 1,2 mm × 1,5 mm e 0,2 mm de folga; abertura dos USB com 0,4 mm de
  folga (deslocada 0,5 mm para o lado com menos placa, conforme a medida); ranhura cega por baixo que segura a
  borda de cima da placa redonda; frestas de ventilação sobre o chip.
- **LED:** um pedaço de filamento transparente de 1,75 mm no furo Ø3, colado e lixado rente, vira guia de luz.

## Imprimir
Uma mesa só: `3mf/Mesa1_Case.3mf` (base em pé + tampa virada), ~37 min, ~20 g de PETG, sem suporte.
3 paredes, 20% gyroid, 5 topo/fundo, brim 5 mm por fora, pé de elefante 0,15 mm (importa no lábio da tampa),
bico 240/235 °C, mesa 78 °C. Regenere com `python gerar_mesa.py`.

**Imprima a tampa primeiro** (é rápida) e teste o encaixe nos USB e na placa redonda antes da base.

## O que deu errado e virou regra
1. **Medida ambígua.** "A placa redonda sobe 2 mm acima da principal" foi lida de um jeito e era outro (a principal
   passa pelo meio da redonda). Resolvido fixando uma referência (Z = 0) e pedindo medidas para cima e para baixo dela,
   com desenho ASCII cotado com letras.
2. **Perguntar o que já estava nas fotos.** O usuário já tinha mostrado que eram dois USB empilhados. Olhe as fotos de
   novo antes de perguntar.
3. **Placa solta na 1ª impressão.** As ranhuras eram retas e 1,5 mm mais fundas que a borda, mas a placa é redonda:
   só tem 27 mm na altura do meio. Trocado por moldura que copia o contorno real. A tampa, desenhada no contorno certo,
   encaixou de primeira.
4. **Perfis do Orca sumiram.** Gravados direto na pasta do usuário, a sincronização na nuvem apagou. Solução: JSON com
   `"type"` importado por Arquivo → Importar → Importar configurações.

## Segurança elétrica
- Antes de soldar, no multímetro (continuidade): o pad de GND apita com a carcaça do USB; o de +12 V com a perna do
  capacitor de entrada sem a faixa.
- O fusível ficava no plugue removido: ligando direto na fiação do carro, ponha fusível em linha de 2–3 A e respeite
  a polaridade (a placa pode não ter proteção contra inversão).
- PETG amolece por volta de 80 °C: na bancada serve; dentro de carro no sol, use ASA.

## Arquivos
- `stl/` — base e tampa já na posição de impressão.
- `3mf/Mesa1_Case.3mf` — projeto do Orca, fatiado.
- `fusion/Case_Carregador.step` — geometria das duas peças.
