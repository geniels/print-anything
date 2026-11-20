---
description: Registra no repositório print-anything as lições desta conversa e, se pedido, o projeto como exemplo
argument-hint: "[o que registrar, ex.: folga da tampa confirmada / exemplo suporte-celular]"
---

Pedido: $ARGUMENTS (se vazio, as lições desta conversa).

Trabalhe na cópia local do repositório print-anything (procure um clone em `~/repos/print-anything`; se não
achar, pergunte). Não edite a cópia instalada do plugin.

1. **Lições:** liste o que foi aprendido de fato: resultado real de impressão, erro cometido e corrigido, valor
   confirmado (folga, temperatura, ângulo). Descarte o que é só opinião ou já está na skill.
2. **Skill:** cada lição vira uma regra curta, com número, na seção certa de `skills/impressao-3d/SKILL.md`, sem
   repetir regra existente. Se a skill passar de ~5 mil tokens, mova detalhes para arquivos de referência na pasta
   da skill e deixe só o ponteiro.
3. **Exemplo (se pedido):** `exemplos/<nome>/` com `stl/` já virados, `3mf/` gerado por um `gerar_*.py` só com
   perfis de sistema + ajustes, `fusion/<nome>.step` (nunca `.f3d`: não dá para conferir o conteúdo), imagens e
   um README com peças, medidas, como imprimir e "o que deu errado e virou regra".
4. **Privacidade:** procure em todos os arquivos novos IP de impressora, ID de usuário do Orca, caminhos com nome
   de usuário e e-mail. Achou, remova antes de seguir.
5. **Testes:** `python -m unittest discover tests` precisa passar.
6. **Publicar:** suba a versão em `.claude-plugin/plugin.json`, faça o commit **só em nome do usuário, sem linha
   de coautoria do Claude**, `git push`, e atualize o plugin instalado
   (`claude plugin marketplace update print-anything` e `claude plugin update print-anything@print-anything`).

Termine com a lista do que entrou (regras e arquivos) e o link do commit.
