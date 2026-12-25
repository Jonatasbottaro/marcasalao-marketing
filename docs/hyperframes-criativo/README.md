# Documentação Criativa HyperFrames — Marca Salão Marketing (HF-004)

> **Nota de consolidação (P-09, 25/12/2026):** este índice e a tabela “Estado atual” abaixo
> são um snapshot histórico da HF-005.2 (30/11/2026) e **não** descrevem o estado vigente.
> Para o estado atual (HyperFrames `0.10.70`, `HF-FIRST-06F.5` encerrada, propagação de
> variáveis dinâmicas V2/V2 Compact corrigida e validada sem `--skip-check`, candidatas
> F2/G2 e previews reais em `<RAIZ>/.workspace/VIDEOS-PARA-AVALIACAO/`), consulte a zona
> vigente de [../contexto/ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md) e
> [../governanca/MAPA-DOCUMENTAL.md](../governanca/MAPA-DOCUMENTAL.md) §19.
> **Classificação:** `DESATUALIZADO` no Apêndice A do mapa; conteúdo histórico preservado
> sem reescrita.

Esta pasta registra a direção, os contratos visuais, os templates, os testes e o handoff
da Operação Master HF-004. A fonte normativa de marca continua em
[`tenants/marca-salao/frame.md`](../../tenants/marca-salao/frame.md),
[`brand-kit.json`](../../tenants/marca-salao/brand-kit.json) e
[`guardrails.json`](../../tenants/marca-salao/guardrails.json).

## Estado atual

| Item | Estado verificado |
|---|---|
| Projeto canônico | [`renderers/hyperframes/compositions/marca-salao/reel-v4`](../../renderers/hyperframes/compositions/marca-salao/reel-v4/index.html) |
| Geometria e duração | 1080×1920, 24,0 s, 30 fps, H.264, zero áudio |
| Hash nativo atual (HF-005.2) | `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3` — 23 arquivos |
| MP4 HF-005.2 (atual) | `.workspace/tmp/hf005/output/reel-v4-hf0052.mp4` — 5.286.851 bytes; SHA-256 `0f006ef52f5556509f37f404c78ae4cdb1fdd6807707b8b15d76e3e8c0f9b0a6` |
| ZIP HF-005.2 (interno) | `.workspace/tmp/hf005/hf0052-reel-v4-delivery.zip` — 5.753.733 bytes; SHA-256 `8e11253fbdc44acf122e4e8bea5990e95fc03fa76e144ad8a2222b6e4d89bcd3` |
| MP4 HF-004.1 preservado | `.workspace/tmp/hf004/output/reel-v4-final-reconciled.mp4` (não substituído) |
| SHA-256 do MP4 HF-004.1 | `058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff` |
| Equivalência com o MP4 anterior | PSNR médio 64,576685 dB; SSIM All 0,999800; 10 pares inspecionados |
| MP4 anterior preservado | `.workspace/tmp/hf004/output/reel-v4-final.mp4`; SHA-256 `925fd444ee5a0231d78ace30da3e716d27523fedde6b7e066c660d3fa563941e` |
| Slots | hook 0–4; agenda 4–8; horários 8–12; agendamentos 12–20; CTA 20–24 |
| Gate de marca | `ok=true`; aprovações visual, editorial e comercial humanas = `false` |
| Comparação HF-003.6 × HF-004 | 20 frames, 10 pranchas lado a lado e contact sheet em `.workspace/tmp/hf004/comparison-hf0036-hf004/` |
| Post e cards | Post 4:5 e quatro cards 1:1 em `renderers/hyperframes/deliverables/`; cinco checks e snapshots finais aprovados, sem fetch externo |
| Regressão HF-004 | `regression-native-08.log`: 75 testes, 0 falhas, 1 skip; exit code 0 |
| Regressão HF-005.4 | **486 testes, 0 falhas, 0 erros, 0 skips**, 486/486 em 398,024 s, exit 0 (`.workspace/logs/hf005/hf0054-suite-full.log`) |
| Chrome/Studio (HF-005.4) | **DESBLOQUEADO**: Chrome completo do sistema no Windows; exportação única e teste de ciclo `completed`; ver [HF-005-4-RELATORIO-DESBLOQUEIO.md](HF-005-4-RELATORIO-DESBLOQUEIO.md) |
| CI Windows/Ubuntu (HF-005.9) | **VERDE nos SHAs finais**: #36 `fc6e707` 10/10, #37 `4255504` 6/6, #38 `950da95` 8/8 completed/success (render real Windows/Ubuntu incluído); push normal `5929b27..950da95`. Runs e IDs no [relatório HF-005.9](HF-005-9-RELATORIO-DIAGNOSTICO-CI.md) |
| CI readiness (HF-005.5) | **HISTÓRICO**: a proposta de `pull_request`/timeout/guarda foi aplicada depois; o workflow atual tem gatilho de PR, timeout de 45 min e concorrência. A afirmação “não executado” descreve somente a HF-005.5 |
| Regressões HF-005.9 | Fast mesclada: **494 testes, 493 aprovados, 1 skip**, exit 0 (385,355 s). Render completa: **365 testes, 364 aprovados, 1 skip**, exit 0 (2948,205 s); primeira tentativa interrompida por timeout, segunda concluiu |
| Studio responsivo (HF-005.9) | Nove páginas × seis larguras, sem overflow documental nem erros de console/página; capturas críticas inspecionadas |
| H.264 sintético (HF-005.9) | **BLOQUEADO** após duas tentativas com `Target.setDiscoverTargets: Target closed`; nenhum MP4 final |
| Check atual | HyperFrames 0.9.103 **não implementa `check --strict`**; `check` sem a flag em HF-005.2: `ok=true`, 0 erros, 0 avisos, incluindo instantes e transições |
| Registry | Prova executável com 13 checks e 14 limitações; variantes A/B renderizadas com 0 áudio e mudanças medidas por PSNR/SSIM |
| Studio nativo | E2E 05 aprovado: persistência, snapshot, divergência, render, pacote, reinício e revisão inválida após mutação |
| Pacote | ZIP final `hyperframes-hf004-1-campaign-v4-final.zip` gerado a partir do HEAD commitado; hash e veredito da versão exata ficam externos ao ZIP em `package-hf004-1-final-verification.json` |

**Bloqueios:** aprovação estética, editorial e comercial humana; validação humana de
legibilidade móvel; decisão Arial/Arimo; licença por item do registry ainda não declarada
(B20); CI dos SHAs finais pendente; H.264 sintético bloqueado pelo
Chromium; oito mídias órfãs preexistentes na auditoria estrita; `main` sem branch
protection/rulesets. A limitação de viewport
interativo registrada na HF-004.2 foi superada pela validação Playwright da HF-005.9 para
navegação e responsividade; isso não equivale a aprovação humana. O log antigo `566066…bfbe` permanece
histórico. O MP4 reconciliado é o canônico técnico, mas continua rascunho interno, não
material liberado para publicação. A revisão independente da HF-004.2 acrescentou três
achados; a HF-005 os tratou: RIP-01 e RIP-03 corrigidos com testes, RIP-02 com guarda
fail-closed e prova de execução no projeto nativo e no gerado (§16.4 do relatório). Situação
atual, achado ACH-01 (hash LF/CRLF), risco residual e itens abertos: [HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md).

## Documentos

| Arquivo | Conteúdo |
|---|---|
| [INVENTARIO-RECURSOS.md](INVENTARIO-RECURSOS.md) | Capacidades verificadas, classificação, evidências e limites do runtime |
| [REGISTRY-E-COMPONENTES.md](REGISTRY-E-COMPONENTES.md) | Execução real dos itens, consumo no Reel v4, proveniência e limitações |
| [SKILLS-E-COMPATIBILIDADE.md](SKILLS-E-COMPATIBILIDADE.md) | Skills oficiais, seis skills próprias, espelhos e decisões de compatibilidade |
| [DIRECAO-CRIATIVA.md](DIRECAO-CRIATIVA.md) | Direções A/B/C, seleção Premium SaaS + Product Motion e arco narrativo |
| [DESIGN-SYSTEM-MOTION.md](DESIGN-SYSTEM-MOTION.md) | Tokens, tipografia, safe zones, câmera, transições e easing |
| [TEMPLATES.md](TEMPLATES.md) | Contratos reutilizáveis, estrutura de cena e checklist de entrega |
| [GUARDRAILS-VISUAIS.md](GUARDRAILS-VISUAIS.md) | Gate técnico, revisão humana, proveniência e testes negativos |
| [PLANO-DE-TESTES.md](PLANO-DE-TESTES.md) | Matriz de testes, resultados, exit codes e casos pendentes |
| [AVALIACAO-V3-V4.md](AVALIACAO-V3-V4.md) | Comparação visual por frames reais e escala 0–5 |
| [GUIA-DO-OPERADOR.md](GUIA-DO-OPERADOR.md) | Jornada no Video Studio, projeto nativo, fila e entrega |
| [EVIDENCIAS.md](EVIDENCIAS.md) | Hashes, relatórios, pranchas e rastreabilidade |
| [RELATORIO-QUALIDADE-HF004-1.md](RELATORIO-QUALIDADE-HF004-1.md) | Veredito técnico consolidado, limitações e bloqueios de liberação |
| [BACKLOG.md](BACKLOG.md) | Pendências priorizadas e critérios de aceite |
| [REVISAO-INDEPENDENTE-PENDENCIAS.md](REVISAO-INDEPENDENTE-PENDENCIAS.md) | Três achados da revisão estática independente (RIP-01/02/03); análise original + estado após a HF-005 |
| [HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md) | Relatório canônico da HF-005: reprodução, correções, testes, ACH-01, risco residual e handoff |
| [HF-005-4-RELATORIO-DESBLOQUEIO.md](HF-005-4-RELATORIO-DESBLOQUEIO.md) | HF-005.4: causa raiz do Chrome, correção no Windows, validação, CI, cache e push |
| [HF-005-5-RELATORIO-CI-PRONTIDAO.md](HF-005-5-RELATORIO-CI-PRONTIDAO.md) | HF-005.5: auditoria do workflow, bloqueio Linux/CI, validação Windows e prontidão de integração |
| [HF-005-5-PROPOSTA-PR.md](HF-005-5-PROPOSTA-PR.md) | Proposta histórica de PR A/B/C, gatilho de CI, dependências, rollback e pendências humanas |
| [HF-005-9-RELATORIO-DIAGNOSTICO-CI.md](HF-005-9-RELATORIO-DIAGNOSTICO-CI.md) | Diagnóstico do run causal, correções #36/#37/#38, regressão, H.264, segurança, integração e pendências humanas |
| [HANDOFF.md](HANDOFF.md) | Estado para retomada portátil, sem autorização automática |
| [PROVENIENCIA-MIDIAS-REEL-V4.md](PROVENIENCIA-MIDIAS-REEL-V4.md) | Fontes, recortes aprovados e capturas bloqueadas |
| [STORYBOARD-REEL-V4.md](STORYBOARD-REEL-V4.md) | Cinco slots, seis tempos narrativos, motion e narração separada |

`skills-proprias/` contém os espelhos documentais das seis skills operacionais em
[`.agents/skills/`](../../.agents/skills). Os espelhos não substituem os scripts.

O detalhamento dos componentes e blocks instalados está em
[REGISTRY-E-COMPONENTES.md](REGISTRY-E-COMPONENTES.md). A presença no lock não implica
integração; os estados FUNCIONAL/PARCIAL/EXPERIMENTAL/NÃO INTEGRADO são definidos lá.

## Política de entrega

VIDEO CLEAN / MKT-VIDEO-002: MP4 sem faixa de áudio, sem legendas narrativas queimadas e
sem SRT por padrão. A narração PT-BR fica em TXT separado, por cena e tempos. Títulos,
chips, badges e CTA são textos gráficos editoriais permitidos. Validação técnica não
equivale a aprovação visual, editorial, comercial ou autorização de publicação.