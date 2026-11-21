---
description: Exporta as peças já viradas, gera o projeto .3mf do Orca fatiado e abre para a auditoria
argument-hint: "[peças e configuração, ex.: tampa e cesto em PETG com 4 paredes]"
---

Carregue a skill `impressao-3d` (seções 4 a 6). Pedido: $ARGUMENTS

1. **Peças e mesas:** confirme quais corpos do Fusion entram (só o que precisa ser impresso) e a posição de
   impressão de cada um. Agrupe no **menor número de mesas**: some as áreas contra a mesa (220 × 220 × 245 na
   Ender-3 V3 KE), tente tudo numa mesa e só divida se não couber ou se as configurações precisarem ser diferentes.
2. **Exportar:** `exportar_stl()` já virado, numa pasta "Pronto para imprimir" ao lado do projeto, com prefixo da
   mesa (`M1_...`). Rode `scripts/stl_balancos.py` em cada STL para decidir se a mesa precisa de suporte.
3. **Perfis:** use os perfis de impressora e filamento do usuário (liste os de `%APPDATA%\OrcaSlicer\user` se não
   souber quais) e um processo de sistema com `--ajuste`. Sem dado para decidir, pergunte.
4. **Gerar e abrir:** `scripts/orca_projeto.py ... --nome-processo "<projeto>" [--suporte] --saida <Mesa>.3mf <stls> --abrir`.
   Confira no resumo que `mesa_gcode` e `bico_gcode` batem com o pedido.
5. **Relatório:** tabela (mesa | peças | tempo | filamento | suporte), confirmando que todas as peças foram fatiadas
   (`pecas_fatiadas`), e a lista de auditoria da seção 6.
   Lembre que o Orca abre pedindo um clique em **Fatiar**.

**Nunca envie para a impressora.** Imprimir é o usuário, no botão do Orca, depois de conferir.
