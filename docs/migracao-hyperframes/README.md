# Migração HyperFrames (HF-001)

Documentação da migração arquitetural que promove o **HyperFrames** a motor principal de
composição e renderização audiovisual do projeto, preservando a fábrica existente como
orquestração, inteligência editorial e governança.

- Decisão canônica: [MKT-VIDEO-003 — HyperFrames como motor audiovisual principal](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md)
- Runtime instalado: [renderers/hyperframes/](../../renderers/hyperframes/README.md)
- Branch técnica: `codex/hyperframes-core-migration` (base: `main` + commits da
  `codex/operacao-resultado-26`, que incluem `frame.md` e o fix VIDEO CLEAN do Studio)
- Estado das rodadas: [CRONOLOGIA-OPERACOES.md](CRONOLOGIA-OPERACOES.md) — HF-001 a
  HF-003.7 nesta branch (`75f8ca9`); HF-004 e HF-004.1 na branch
  `codex/hyperframes-creative-hf004` (`296c130`); HF-004.2 é o fechamento documental
  registrado lá. **Nenhuma dessas branches foi integrada à `main`.**
  HF-006 (consolidação da produção + migração nativa da NS-001) na branch
  `codex/hf006-hyperframes-production-consolidation` (base `main` @ `f07c1c9`),
  com PRs Draft **#46** (Trilha A, base `main`) e **#47** (Trilha B, base na
  branch `codex/hf006-trilha-a`); igualmente não integrada.

## Índice

| Documento | Conteúdo |
| --- | --- |
| [INVENTARIO-DOCUMENTAL.md](INVENTARIO-DOCUMENTAL.md) | Classificação dos documentos existentes relevantes à migração |
| [INVENTARIO-FUNCIONAL.md](INVENTARIO-FUNCIONAL.md) | Funcionalidades em código × documentação; lacunas |
| [MATRIZ-DE-MIGRACAO.md](MATRIZ-DE-MIGRACAO.md) | Recurso → destino (MANTER/ADAPTAR/MIGRAR/FALLBACK/LEGADO) |
| [ARQUITETURA-ALVO.md](ARQUITETURA-ALVO.md) | Arquitetura HyperFrames-first e fluxo ponta a ponta |
| [CONTRATOS-E-ADAPTADORES.md](CONTRATOS-E-ADAPTADORES.md) | Mapeamento de contratos → composição HyperFrames |
| [DECISOES-E-CONFLITOS.md](DECISOES-E-CONFLITOS.md) | Contradições históricas e sua resolução |
| [PLANO-DE-EXECUCAO.md](PLANO-DE-EXECUCAO.md) | Fases, estado e próximos passos |
| [CRITERIOS-DE-ACEITE.md](CRITERIOS-DE-ACEITE.md) | Critérios de conclusão verificáveis |
| [RUNBOOK-OPERACIONAL.md](RUNBOOK-OPERACIONAL.md) | Operação diária do novo motor |
| [ATUALIZACOES-E-ROLLBACK.md](ATUALIZACOES-E-ROLLBACK.md) | Política de atualização e reversão |
| [EVIDENCIAS.md](EVIDENCIAS.md) | Registro de evidências por fase |
| [CRONOLOGIA-OPERACOES.md](CRONOLOGIA-OPERACOES.md) | Sequência HF-001 → HF-004.2: objetivo, entregas, evidências, commits, bloqueios e encadeamento por rodada |
| [RELATORIO-MASTER.md](RELATORIO-MASTER.md) | Relatório master A–AD da operação (status por fase + evidências) |
| [HF-006-RELATORIO-CONSOLIDACAO.md](HF-006-RELATORIO-CONSOLIDACAO.md) | HF-006: auditoria do pipeline, roteamento explícito de motor, composição nativa NS-001 HF v1, determinismo, comparação com v2.9.1 (seções A–R) |
| [HF-006-HANDOFF.md](HF-006-HANDOFF.md) | HF-006: continuidade, evidência local, decisões humanas pendentes e contenção |

## Estado em uma linha

**Operação concluída na branch técnica** (F0–F18): runtime 0.9.103 pinado e
validado, adaptador + Studio/fila + templates + stills entregues, piloto
HF-PILOTO-001 renderizado (VIDEO CLEAN), determinismo provado, gate CI em
rascunho, relatório master A–AD versionado — **sem merge para `main`**;
pendências do titular em [RELATORIO-MASTER.md](RELATORIO-MASTER.md) (seção AC).

## Regras que governam esta migração

- `AGENTS.md` na íntegra: portabilidade (`<RAIZ>`), worktrees, `.workspace/`, handoff.
- VIDEO CLEAN ([MKT-VIDEO-002](../decisoes/MKT-VIDEO-002-video-clean-narracao-separada.md)):
  sem áudio, sem legendas queimadas, sem SRT por padrão, narração TXT separada.
- Guardrails multi-tenant e `autoPublish: false`; sem publicação/merge/deploy.
- Templates históricos (`templates/`) são terceiros/gerados: não editar.
- Nada é declarado concluído sem evidência executável ([EVIDENCIAS.md](EVIDENCIAS.md)).
