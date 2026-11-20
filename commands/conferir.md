---
description: Confere a peça ou o conjunto aberto no Fusion (volume, interferência, balanços, foto) sem alterar nada
argument-hint: "[peça ou ponto a conferir]"
---

Carregue a skill `impressao-3d` e siga a seção 3. Use o MCP oficial do Fusion com os auxiliares
(`scripts/fusion_helpers.py`, caminho indicado na skill), sempre com `readOnly: true`: **não altere o modelo**.

Foco pedido: $ARGUMENTS (se vazio, o documento ativo inteiro).

1. Liste os corpos com volume (mm³) e caixa (mm). Se houver contas à mão nesta conversa, compare cada uma.
2. `interferencias()` entre todos os corpos (ignore os de referência, como "Agua..."): pares e volume sobreposto.
3. Para cada peça imprimível: exporte um STL temporário (pasta de rascunho) já na posição de impressão e rode
   `scripts/stl_balancos.py`; explique cada região grande no ar (ponte, suporte ou desprezível).
4. Pergunte-se "por onde essa peça entra?" para cada peça que monta em outra.
5. Uma foto (`screenshot`, isométrica, ~800 × 560) e olhe a imagem.

Responda com uma tabela curta (peça | volume | interferência | balanços | montagem) e, embaixo, só os problemas
encontrados e o que não foi possível conferir.
