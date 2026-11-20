---
description: Confere a peça ou o conjunto aberto no Fusion (volume, interferência, balanços, foto) sem alterar nada
argument-hint: "[peça ou ponto a conferir]"
---

Carregue a skill `impressao-3d` e siga a seção 3. Use o MCP oficial do Fusion com os auxiliares
(`scripts/fusion_helpers.py`, caminho indicado na skill). **Não altere a geometria**: scripts de leitura com
`readOnly: true`. Exceção: para a foto, pode ocultar corpos e restaurar a visibilidade no mesmo script.

Foco pedido: $ARGUMENTS (se vazio, o documento ativo inteiro).

1. Liste os corpos com volume (mm³) e caixa (mm). Se houver contas à mão nesta conversa, compare cada uma.
2. `interferencias()` entre todos os corpos (ignore os de referência, como "Agua..."): pares e volume sobreposto.
3. Para cada peça imprimível: exporte um STL temporário (pasta de rascunho) já na posição de impressão e rode
   `scripts/stl_balancos.py`; explique cada região grande no ar (ponte, suporte ou desprezível).
4. Pergunte-se "por onde essa peça entra?" para cada peça que monta em outra. Furos de parafuso (passante +
   furo-guia) contam como fixação: parafusos não costumam ser modelados.
5. **Intenção antes de apontar erro:** procure as notas do projeto (README ao lado dos arquivos exportados ou o
   exemplo de mesmo nome no plugin). Folga fora da regra pode ser proposital (epóxi, cola quente, pressão); se não
   houver nota, liste como pergunta, não como problema.
6. Uma foto (isométrica, ~800 × 560) com só as peças do foco visíveis; restaure a visibilidade e olhe a imagem.

Responda em **até ~30 linhas**: uma tabela curta (peça | volume | interferência | balanços | montagem), depois só
os problemas, as perguntas sobre intenção e o que não foi possível conferir. Detalhe fica para quando o usuário pedir.
