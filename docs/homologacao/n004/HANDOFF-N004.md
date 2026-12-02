# Handoff — N-004 (prontidão de campanhas)

- **Operação:** N-004 — preparação editorial e operacional da homologação
- **Data:** 02/12/2026
- **Raiz:** `<RAIZ>` desta estação (`git rev-parse --show-toplevel`)
- **Worktree:** `<RAIZ>/.workspace/worktrees/n004`
- **Branch:** `codex/n004-campaign-readiness`
- **Base:** `origin/main` @ `f07c1c9`
- **Escopo executado:** análise, documentação e commit na branch própria. **Sem** merge, sem PR empilhada, sem publicação, sem alteração de `platform/`, `renderers/`, `tools/`, `tools/studio/`, workflows, contratos, schemas ou da `main`.

## 1. O que foi produzido

| Arquivo | Conteúdo |
| --- | --- |
| `README.md` | índice e regra de uso do pacote |
| `INVENTARIO-CAMPANHAS.md` | 2 campanhas editoriais + 14 de fábrica; material, versão, estado e pendência; as três "NS-001" |
| `NS001-ANALISE-EDITORIAL.md` | objetivo, público, mensagem, corte aprovado, mapa v1→v2.8, comparação de masters, conformidade e recomendação |
| `NS001-CTA-E-DESTINO.md` | CTA, verificação HTTP de 02/12, conteúdo do destino, alternativas A–D, mecânica por canal, mensuração |
| `IDENTIDADE-MARCA-SALAO.md` | três nomes, sistema de vídeo, sistema de feed, conflito da opção A, tipografia, divergências I-1 a I-7 |
| `MULTITRACK-HUB-HOMOLOGACAO.md` | identidade, 4 campanhas, destinos, faixa silenciosa (causa e opções), roteiro de teste |
| `CHECKLIST-QA-EDITORIAL.md` | cinco camadas de QA, com critérios e evidência por camada |
| `PLANO-PILOTO-OPERACIONAL.md` | 9 etapas com entrada, arquivos, critério, responsável, evidência e bloqueio |
| `PENDENCIAS-E-DECISOES.md` | P0–P3 com evidência, impacto, solução, dependência da N-003 e decisão humana; D-N1 a D-N7 |
| `HANDOFF-N004.md` | este documento |

## 2. Método

- Leitura direta dos documentos de campanha, tenant, marca, decisão e histórico.
- Conferência das mídias realmente presentes na estação (FFprobe, SHA-256, contagem de streams).
- Verificação HTTP do destino em 02/12/2026 (HEAD, sem sessão).
- Execução do validador de guardrails do próprio projeto sobre narrações e SRT.
- Nenhuma renderização, nenhuma suíte pesada, nenhuma chamada paga.

## 3. Validações executadas

| Validação | Resultado |
| --- | --- |
| `git diff --check` | sem erros de whitespace |
| Links relativos deste pacote | conferidos um a um (ver §6) |
| Referências a arquivos citados | conferidas contra o disco |
| Contagens de campanhas/tenants | 5 tenants, 14 campanhas, 56 slots |
| Versões da NS-001 | v1, v2, v2.1–v2.8 com duração, hashes e presença de mídia |
| `validate_text_against_guardrails` | v1 limpo; v2.8 com 1 violação real ("no-show") |
| FFprobe da v1 | 1080×1920, 30 fps, 47,0 s, 1 vídeo / 0 áudio |
| HTTP do destino | `/conheca-a-agenda` 404; `/` 200; `/gestor` 200 |
| Escopo de arquivos alterados | apenas `docs/homologacao/n004/**` |

Não executados, por decisão de escopo: suíte completa, render, gates de release, publicação.

## 4. Integração recomendada

1. **Base:** hoje, `main` (`f07c1c9`). O pacote é aditivo e não edita documento canônico que a N-003 esteja alterando (`docs/contexto/*`, `docs/README.md`, `docs/governanca/*`, `docs/auditorias/*`).
2. **Se a N-003 for integrada antes:** rebasear esta branch sobre a nova `main`; o diff deve continuar restrito a `docs/homologacao/n004/`. Conflito esperado: nenhum, salvo se a N-003 criar o mesmo diretório.
3. **Não empilhar** esta branch na PR #40 nem na N-003 sem necessidade: o conteúdo não depende do código novo, e o empilhamento dificulta a leitura do diff.
4. **PR:** pode ser aberta em Draft quando a base estiver correta e o diff contiver **somente** os documentos N-004. Se a base for a `main` desta data, o diff é exatamente isso.
5. **Índice:** `docs/README.md` **não** foi alterado de propósito, para não conflitar com a N-003. Ao integrar, adicionar uma linha em "Homologação e campanhas" apontando para `docs/homologacao/n004/README.md`.

## 5. O que este pacote não resolve

- Não escolhe master, não aprova peça, não corrige o destino, não publica.
- Não altera código, motor, gate, contrato ou CI.
- Não remove mídia órfã, não reescreve histórico, não muda `.gitignore`.
- Não substitui a decisão do titular em D-N1 a D-N7.

## 6. Nota sobre os links

Todos os links deste pacote são relativos ao repositório. Arquivos de mídia em `.workspace/` são citados como caminho relativo à raiz e **não** são versionados; por isso, quando a mídia não existe na estação, o documento diz isso explicitamente em vez de sugerir que ela está presente.

## 7. Próxima ação segura

Ler `PENDENCIAS-E-DECISOES.md` §5 e responder **D-N1** (qual objeto é a NS-001). É a única decisão que destrava as etapas 3 a 8 do piloto; as demais podem ser tomadas em paralelo, mas nenhuma publicação ocorre antes de D-N2, D-N5, D-N6 e D-N7.
