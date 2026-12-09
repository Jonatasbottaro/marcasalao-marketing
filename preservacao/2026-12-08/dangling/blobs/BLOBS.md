# Blobs pendurados exclusivos (MKT-BACKUP-01)

**Correção de uma afirmação anterior desta missão.** A primeira leitura dos objetos
pendurados registrou que os blobs do `git fsck` já eram alcançáveis por refs. A
medição estava inválida: o extrator de SHA cortou o primeiro caractere de cada hash
(offset errado na linha `dangling blob <sha>`), produzindo 15 prefixes inexistentes,
que naturalmente não apareciam na lista de objetos alcançáveis. Refeita a extração por
campo, o resultado é o oposto:

- **os 15 dangling blobs não são alcançáveis por nenhuma ref** local ou remota
  (comparação com `git rev-list --objects --all`, 13.134 objetos);
- existem somente no `.git` desta estação e seriam perdidos na formatação;
- total de conteúdo: 568.717 bytes.

Cada objeto foi extraído com `git cat-file blob` para este diretório e o hash do
arquivo gravado foi conferido contra o hash do objeto (`git hash-object`): os 15
voltaram **idênticos**, prova de fidelidade byte a byte. O nome do arquivo é o
prefixo de 12 caracteres do SHA mais a extensão inferida pelo conteúdo.

## Tabela dos 15 blobs

| SHA | Bytes | Tipo | Arquivo | Sonda de conteúdo | Candidato versionado | Histórico |
| --- | --- | --- | --- | --- | --- | --- |
| `95cd2d2c7169` | 129.279 | código Python | `95cd2d2c7169.py` | `seguranca (Host/Origin, contencao a raiz, midia por referencia verificada no` | `tools/tests/test_video_studio.py` | nenhum commit em nenhuma ref |
| `315fc5325b16` | 129.232 | código Python | `315fc5325b16.py` | `seguranca (Host/Origin, contencao a raiz, midia por referencia verificada no` | `tools/tests/test_video_studio.py` | nenhum commit em nenhuma ref |
| `72c88f8e2746` | 109.512 | documento | `72c88f8e2746.md` | `Base deste índice: 'origin/main' @ 'f07c1c9a' (reconfirmada por 'git fetch' em 02/12/2026,` | *(nenhum)* | nenhum commit em nenhuma ref |
| `8b2aab23723a` | 44.558 | documento | `8b2aab23723a.md` | `'codex/n003-operational-readiness', empilhada sobre a head da PR #40 ('577f63ab'). Head desta` | *(nenhum)* | nenhum commit em nenhuma ref |
| `357721a5096f` | 42.106 | documento | `357721a5096f.md` | `Modo da auditoria:** somente leitura, simulação e preparação; nenhum merge executado dentro das fases I-006-A…H. A **§Q*` | *(nenhum)* | nenhum commit em nenhuma ref |
| `84608d86ece7` | 35.676 | documento | `84608d86ece7.md` | `Data: 2026-12-02. Branch: 'codex/n003-operational-readiness' (empilhada sobre a base da` | *(nenhum)* | nenhum commit em nenhuma ref |
| `0d784ab2c251` | 21.187 | documento | `0d784ab2c251.md` | `710–865: G.1 estrutura narrativa, G.2 duração, G.3 motion design, G.4 flexibilidade editorial).` | *(nenhum)* | nenhum commit em nenhuma ref |
| `c78d5ab0bb1c` | 16.016 | documento | `c78d5ab0bb1c.md` | `Este documento registra o que foi efetivamente gerado e medido. O veredito continua sendo humano: a v2.9 é uma **candida` | *(nenhum)* | nenhum commit em nenhuma ref |
| `83df47ed9c38` | 15.364 | documento | `83df47ed9c38.md` | `1343–1440: N.1 cenário de referência, N.2 segunda instância independente, N.3 restrições do` | *(nenhum)* | nenhum commit em nenhuma ref |
| `83219eb72d84` | 9.182 | composição HTML | `83219eb72d84.html` | `html lang="pt-BR" data-resolution="portrait" id="main-composition` | `renderers/hyperframes/compositions/marca-salao/compose-index.html` | nenhum commit em nenhuma ref |
| `24322b2f5b32` | 5.212 | composição HTML | `24322b2f5b32.html` | `meta name="viewport" content="width=1920, height=1080` | `.agents/skills/hyperframes-animation/examples/comparison-split-cards.html`, `.agents/skills/hyperframes-animation/examples/concept-demo-decode-pan.html`, `.agents/skills/hyperframes-animation/examples/cta-morph-press.html` (+45) | nenhum commit em nenhuma ref |
| `32fda2a27b9e` | 3.746 | composição HTML | `32fda2a27b9e.html` | `Captura em tela cheia com scrim de legibilidade e zoom lento` | `renderers/hyperframes/compositions/marca-salao/demo.html` | nenhum commit em nenhuma ref |
| `2a244898cffe` | 2.983 | composição HTML | `2a244898cffe.html` | `Card de marca em fundo #121620 com badge, headline e subline centrados` | `renderers/hyperframes/compositions/marca-salao/hook.html` | nenhum commit em nenhuma ref |
| `476c5df543db` | 2.946 | composição HTML | `476c5df543db.html` | `Card de marca com convite centrado, sem aparência de botão` | `renderers/hyperframes/compositions/marca-salao/cta.html` | nenhum commit em nenhuma ref |
| `4a2f487e1dc4` | 1.718 | documento | `4a2f487e1dc4.md` | `Produz a candidata **NS-001 v2.9** do Marca Salão aplicando as três decisões humanas de 02/12/2026 e as oito correções d` | *(nenhum)* | nenhum commit em nenhuma ref |

## Como ler a coluna de candidatos

Um dangling blob não carrega metadados de caminho, e `git log --all --find-object=<sha>`
não retornou commit algum para nenhum dos 15: esse conteúdo nunca entrou em uma árvore
commitada. A coluna **Candidato versionado** é obtida comparando a linha mais
distintiva do blob com a mesma sonda nos arquivos versionados do branch. É
**indício de família, não prova de origem** - o blob é uma variante, não o arquivo
publicado. Onde a coluna está vazia, não existe arquivo versionado com aquela sonda.

## O que isto muda na auditoria

Estes 15 blobs entram na superfície de perda que a missão veio fechar. Depois do push
deste branch, passam a `PRESERVADO_BRANCH_REMOTA`. Nenhum deles é candidato a merge na
main nesta missão: o conteúdo equivalente já publicado (relatórios N-003 e I-006,
Fases G/N da R4.2, NS-001 v2.9, `PROXIMOS-PASSOS.md`) cobre o mesmo terreno, e abrir
revisão de variante de rascunho expandiria o escopo proibido pela seção 4 do PROMPT
MASTER. A decisão de aproveitá-los ou descartá-los fica com o titular, com os bytes
já seguros no remoto.

## Segurança

Os 15 blobs foram lidos nesta tarefa: são documentação markdown, HTML de composição
HyperFrames e testes Python. Nenhum token, senha, chave de API ou credencial
identificada nos conteúdos.

