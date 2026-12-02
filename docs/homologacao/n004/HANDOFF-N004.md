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
| `NS001-DESTINOS-MATRIZ.md` | 12 rotas testadas, critérios K1–K8, matriz de 6 candidatos, teste de aceite do destino |
| `NS001-NARRACAO-CORRIGIDA.md` | 3 propostas para a v2.8, validadas contra guardrails, com tempos e comparação |
| `DECISOES-HUMANAS-N004.md` | D-N1 a D-N7 com alternativas, consequência e recomendação; ordem de decisão |
| `BRIEFING-AUDIO-SILENCIOSO-N003.md` | defeito do áudio AAC: reprodução mínima, causa, opções, critérios T1–T7 |
| `CONTRATO-DISPONIBILIDADE-MIDIA.md` | `presentOnDisk` → quatro estados com `checkedAt` e integridade |
| `IDENTIDADE-MARCA-SALAO.md` | três nomes, sistema de vídeo, sistema de feed, conflito da opção A, tipografia, divergências I-1 a I-7 |
| `MULTITRACK-HUB-HOMOLOGACAO.md` | identidade, 4 campanhas, destinos, faixa silenciosa (causa e opções), roteiro de teste |
| `CHECKLIST-QA-EDITORIAL.md` | cinco camadas de QA, com critérios e evidência por camada |
| `PLANO-PILOTO-OPERACIONAL.md` | 9 etapas com entrada, arquivos, critério, responsável, evidência e bloqueio |
| `PENDENCIAS-E-DECISOES.md` | P0–P3 com evidência, impacto, solução, dependência da N-003 e decisão humana; D-N1 a D-N7 |
| `NS001-COMPARACAO-FINAL.md` | sete perguntas, inventário de mídia verificado, candidata para revisão |
| `NS001-FICHA-HOMOLOGACAO-V28.md` | ficha de homologação da candidata: identificação, ficha técnica, VIDEO CLEAN, mapa de cenas, texto em tela, medições, condições de CTA e estado de D-N1 a D-N7 |
| `NS001-AVALIACAO-EDITORIAL-V28.md` | parecer editorial e visual da v2.8: oito achados com evidência, dez dimensões, comparação com as referências e plano da v2.9 |
| `RELATORIO-FINAL-N004.md` | relatório final A–O |
| `PR-BODY.md` | corpo pronto para a PR Draft |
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
| Links relativos deste pacote | conferidos por script (ver §6) |
| Referências a arquivos citados | conferidas contra o disco |
| Contagens de campanhas/tenants | 5 tenants, 14 campanhas, 56 slots, 42 pacotes sociais |
| Versões da NS-001 | v1, v2, v2.1–v2.8 com duração, hashes e presença de mídia; **v1 ausente**, v2–v2.8 presentes |
| `validate_text_against_guardrails` | v1 SRT 0; v1 narração 1 falso positivo ("lembrete" em checklist); v2.7/v2.8 original 1 real ("no-show"); `_final` 1 só na anotação técnica; P-A/P-B/P-C **0 violações** |
| FFprobe dos masters | v2–v2.8: 1080×1920, 30 fps, 1 vídeo / 0 áudio; v1 não medido (arquivo ausente) |
| Reprodução do áudio silencioso | clipe de 1 s: 1 stream AAC, `mean_volume = max_volume = -91,0 dB` |
| HTTP do destino (GET) | `/conheca-a-agenda` 404; `/` 200; `/para-empresas` 200; `/salons/studio-bella-demonstracao` 200; `/gestor` 200 (login); `/precos` 404 |
| Checklists × disco | 14/14 com `presentOnDisk: true`; 0/14 com MP4 no disco; 0 MP4 rastreados |
| PR existente para a head | **0 resultados** na busca do GitHub em 02/12/2026 |
| Escopo de arquivos alterados | apenas `docs/homologacao/n004/**` |
| Guardrail sobre o **texto em tela** da v2.8 (rodada 3) | C1: 2 violações (`No-show`, `A pagar`) · C2: 2 · C3: 0 · C4: 0 |
| Área segura medida (rodada 3) | cenas 1, 2 e 4 dentro; **cena 3 de 16 px a 1058 px** contra 65 px exigidos |
| Contraste (rodada 3) | 7,38:1 petróleo/menta; 5,26:1 microcopy; chips 8,18:1 a 8,57:1 |
| Determinismo do master (rodada 3) | 6 cópias com o mesmo SHA-256, incluindo a reexecução `reexec-clean` |

Não executados, por decisão de escopo: suíte completa, render, gates de release, publicação.

## 4. Integração recomendada

### 4.1 Estado da PR

| Item | Valor |
| --- | --- |
| Branch | `codex/n004-campaign-readiness` |
| SHA de partida | `7eec740` (3 commits sobre `f07c1c9`); rodada 3 parte de `528ce91` |
| Base necessária | `main` @ `f07c1c9` |
| PR | **ainda não criada** — busca no GitHub em 02/12/2026 retornou 0 resultados para a head; o `gh` portátil (2.63.2) existe em `.workspace/tools/gh`, mas não está autenticado; o navegador não tem sessão GitHub |
| Link de criação | `https://github.com/Jonatasbottaro/marcasalao-marketing/compare/main...codex/n004-campaign-readiness?expand=1` |
| Título sugerido | `docs(homologacao): pacote N-004 de prontidão de campanhas` |
| Corpo | [`PR-BODY.md`](PR-BODY.md) (versionado nesta branch) |

A criação da PR exige uma ação autenticada do titular. O bloqueio é de credencial, não de conteúdo: branch enviada, diff conferido, 20 documentos no lugar.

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

Ler `PENDENCIAS-E-DECISOES.md` §5 e responder **D-N1** (qual objeto é a NS-001) — **sobre o corte corrigido (v2.9)**, não sobre o master atual. É a única decisão que destrava as etapas 2 a 8 do piloto; as demais podem ser tomadas em paralelo, mas nenhuma publicação ocorre antes de D-N2, D-N5, D-N6 e D-N7.

## 8. Rodada 3 — encerramento (02/12/2026)

**O que foi feito:** ficha de homologação da v2.8 e parecer editorial/visual, com leitura de quadros, medição de área segura e contraste, análise de cortes e auditoria do texto em tela contra o guardrail do tenant.

**O que mudou no diagnóstico:** a v2.8 reprova no próprio guardrail por texto que está na imagem ("No-show" a 144 px, chips "A pagar"/"Pago"). As rodadas anteriores não viram porque só se auditava texto falado. A correção é fechada (8 itens) e exige re-render — fora do escopo desta operação.

**O que melhorou no diagnóstico:** a reprodução determinística foi comprovada (mesmo SHA-256 em reexecução independente), o que permite resolver P1-4 por re-render em vez de transporte de binário.

**Achados preservados:** quadros em `.workspace/logs/n004/frames-v28/` (10 arquivos, 1,8 MB — locais, não versionados; reproduzíveis pelos comandos da ficha §10). A varredura de 88 quadros a 4 fps usada na análise de cortes foi descartada após a medição; regenera-se com `fps=4` sobre o mesmo master. Scripts de medição em `.workspace/tmp/n004/`.

**Nada foi renderizado, publicado, agendado ou aprovado.** O master não foi alterado: hash e tamanho permanecem `8e2406f7…1962fc` / 325.969 bytes.

**A N-004 encerra nesta rodada.** Não abrir novas frentes de desenvolvimento a partir deste pacote.
