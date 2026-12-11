# Dossiê MKT-BACKUP-01 / MKT-BACKUP-01B

Evidências da missão de preservação, integração e preparação da estação para formatação
(08–09/12/2026). Estas são cópias **sanitizadas** para publicação: caminhos absolutos da estação
foram trocados por `<RAIZ>` e endereços de e-mail foram mascarados. Os originais íntegros
permanecem em `<RAIZ>/.workspace/logs/pre-format-backup/` e no pacote externo.

| Arquivo | Conteúdo |
| --- | --- |
| `06-RELATORIO-SEGURANCA.md` | auditoria de credenciais, dados pessoais e superfície do repositório |
| `07-COMMITS-E-PUSHES.md` | refs publicadas, merge da PR #61 e contenção das branches locais |
| `08-PULL-REQUESTS-E-MERGES.md` | PR #61 e estado das demais PRs do repositório |
| `09-RESULTADOS-TESTES.md` | CI, prova de recuperação em clone limpo, manifestos e bundles |
| `10-VERIFICACAO-RECUPERACAO.md` | recuperação medida em clone independente, antes e depois do merge |
| `11-PENDENCIAS-FORMATACAO.md` | bloqueios, decisões do titular e auditoria de perda |
| `12-RELATORIO-FINAL-MKT-BACKUP-01B.md` | relatório final da rodada B: integrações, preservação, restauração, segurança e parecer de formatação |
| `13-FECHAMENTO-BK002-DESTINO-2026-12-10.md` | destino autorizado do pacote, conferência no destino, cadeia B1 → B2 → B3 e estado da estação atual |
| `backup-state.json` | estado consolidado legível por máquina (refs, hashes, bundles, pacote, gates) |

Contexto: [../RESTAURACAO-POS-FORMATACAO.md](../RESTAURACAO-POS-FORMATACAO.md),
[../../contexto/ESTADO-ATUAL.md](../../contexto/ESTADO-ATUAL.md) (seção BK-002) e
[../../contexto/HANDOFF.md](../../contexto/HANDOFF.md).

Este dossiê **não** autoriza formatar, publicar, agendar, implantar nem reativar automações.
