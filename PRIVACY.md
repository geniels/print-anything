# Política de privacidade do print-anything

Última atualização: 18 de dezembro de 2026.

O print-anything é um plugin do Claude Code. Ele não tem servidor próprio, não coleta dados e não envia nada
para o autor do plugin.

## O que o plugin acessa
- **Fusion 360 no seu computador.** O plugin declara o servidor MCP do próprio Fusion em `http://127.0.0.1:27182/mcp`.
  O endereço é local: a conexão não sai da sua máquina. O tratamento de dados dentro do Fusion segue a política da
  Autodesk.
- **Perfis do OrcaSlicer.** Os scripts leem os perfis de impressora, filamento e processo da pasta do OrcaSlicer
  para montar o projeto `.3mf`. Eles não gravam nada nessa pasta.
- **Arquivos do projeto.** Os scripts leem e gravam STL, `.3mf` e imagens nas pastas que você indicar.
- **Impressora na rede local (opcional).** A skill pode orientar o Claude a **ler** o estado de uma impressora com
  Klipper/Moonraker na sua rede, como a malha da mesa e o log. Comandos para a impressora só são enviados com a sua
  autorização. O plugin nunca envia uma impressão: imprimir é sempre você, no OrcaSlicer.

Os scripts do plugin não acessam a internet.

## O que passa pelo Claude
O que o Claude lê durante o uso (mensagens, fotos, trechos de arquivos, resultados dos scripts) é tratado pela
Anthropic, conforme a política de privacidade dela: https://www.anthropic.com/legal/privacy.

## Contato
Dúvidas ou problemas: abra uma issue em https://github.com/geniels/print-anything/issues.

---

## Summary (English)
print-anything is a Claude Code plugin with no server of its own. It collects no data and sends nothing to its
author. It talks only to Fusion 360's local MCP server (127.0.0.1), reads OrcaSlicer profiles, and reads and writes
project files on your machine. The skill may let Claude read the status of a Klipper/Moonraker printer on your local
network; commands go to the printer only with your approval. The plugin's scripts make no internet requests.
Content that Claude reads is handled under Anthropic's privacy policy: https://www.anthropic.com/legal/privacy.
