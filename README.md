# print-anything

Plugin do [Claude Code](https://claude.com/claude-code) para projetar peças de impressão 3D no **Fusion 360**
e preparar a impressão no **OrcaSlicer**: da medida no paquímetro até um projeto `.3mf` pronto para
auditar e mandar para a impressora.

Nasceu de projetos reais (veja `exemplos/`): uma case para a placa de um carregador veicular e um sump de
aquário pendurado com bomba impressa. Cada regra e cada script aqui resolve um erro que aconteceu de verdade.

## O que tem
| Parte | O que faz |
|---|---|
| `skills/impressao-3d/SKILL.md` | O conhecimento: fluxo, regras de projeto para FDM, conferências obrigatórias, armadilhas do Fusion e do Orca, PETG sem empenar. O Claude carrega sozinho quando o assunto é impressão 3D. |
| `agents/projetista-3d.md` | Subagente que executa o fluxo inteiro e devolve um relatório. |
| `commands/` | Atalhos: `/print-anything:conferir` (volume, interferência, balanços, foto, sem alterar nada), `/print-anything:mesa` (exporta, gera o `.3mf` e abre no Orca), `/print-anything:registrar` (grava lições e exemplos neste repositório). |
| `.mcp.json` | Conecta o MCP oficial do Fusion (`http://127.0.0.1:27182/mcp`) ao instalar o plugin. |
| `scripts/fusion_helpers.py` | Funções para os scripts do MCP do Fusion: sólidos em mm, volume, interferência, teste de dobradiça, fotos, exportar STL já virado. |
| `scripts/stl_balancos.py` | Lê um STL e lista as regiões que imprimem no ar, por altura e área. |
| `scripts/orca_projeto.py` | Gera o `.3mf` do Orca com perfis completos, ajustes, tipo de mesa e já fatiado; confere temperaturas no G-code. |
| `scripts/abrir_no_orca.py` | Abre um `.3mf` pronto na interface do Orca para a auditoria (o `orca_projeto.py --abrir` gera e abre). Imprimir é sempre no botão do Orca. |
| `scripts/orca_perfis.py` | Resolve a herança de perfis do Orca dentro da marca certa e calcula o que difere do perfil de sistema. |
| `scripts/encaixar_mesa.py` | Encaixa muitas peças soltas no menor número de mesas pela silhueta, só com giro de 0 ou 180°. O `orca_projeto.py --manter-posicao` usa a posição gravada. |
| `scripts/comparar_fontes.py` | Compara fontes candidatas com o texto de uma foto, na perspectiva dela, e avisa quando dá empate. |
| `exemplos/case-carregador/` | Case de duas peças para placa eletrônica: moldura no contorno da placa, tampa por pressão, guia de luz do LED. |
| `exemplos/sump-pendurado/` | Sump com bomba centrífuga impressa: 3 mesas, dobradiça, peças desmontáveis, conta de esforço das garras. |

## Requisitos
- Windows com **Python 3.10+**.
- Só para `encaixar_mesa.py` e `comparar_fontes.py`: `pip install numpy scipy pillow`.
- **OrcaSlicer** instalado (padrão `C:\Program Files\OrcaSlicer`; outro lugar: variável `ORCA_DIR`).
- **Fusion 360** com o MCP oficial da Autodesk ativado (Preferências → Geral → API → Fusion MCP Server). O plugin
  já conecta o Claude Code a ele na porta padrão 27182; se a sua for outra, ajuste `.mcp.json`.
  Sem o Fusion, os scripts do Orca e de balanços funcionam sozinhos.

## Instalar no Claude Code
Repositório privado: o Claude Code usa as credenciais do git/GitHub da máquina.
```
/plugin marketplace add geniels/print-anything
/plugin install print-anything@print-anything
```
Ou a partir de uma cópia local: `/plugin marketplace add C:\caminho\para\print-anything`.

## Usar
Atalhos: `/print-anything:conferir`, `/print-anything:mesa [peças]`, `/print-anything:registrar [lição]`.

Ou peça normalmente, por exemplo:
- "Modela uma case para esta placa; as medidas são ..."
- "Essa peça imprime sem suporte?"
- "Gera o projeto do Orca desta mesa com PETG."

Os scripts também rodam direto:
```
python scripts/stl_balancos.py peca.stl
python scripts/orca_projeto.py --impressora "Creality Ender-3 V3 KE 0.4 nozzle" ^
  --filamento "Creality Generic PETG @Ender-3V3-all" --processo "0.20mm Standard @Creality Ender3V3KE" ^
  --ajuste wall_loops=4 --ajuste-filamento hot_plate_temp=78 --mesa "High Temp Plate" ^
  --suporte --saida Mesa1.3mf peca.stl
```
Os nomes de perfil podem ser de sistema ou seus (o script procura em `%APPDATA%\OrcaSlicer\user`).

## Testes
```
python -m unittest discover tests
```

## Limites conhecidos
- Testado com OrcaSlicer 2.3/2.4 e perfis da Creality Ender-3 V3 KE. Outras impressoras devem funcionar,
  mas não foram testadas.
- Validado na interface do OrcaSlicer 2.4 (nov/2026): o `.3mf` abre com os perfis e valores certos, sem
  campos marcados como alterados. Mesmo assim, confira antes de imprimir (lista na skill, seção 6).

## Privacidade
O plugin não coleta dados e não acessa a internet: veja [PRIVACY.md](PRIVACY.md).

## Licença
MIT: veja [LICENSE](LICENSE).
