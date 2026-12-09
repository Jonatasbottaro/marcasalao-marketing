# 06 — Relatório de testes (Etapa L)

Missão: MKT-FINAL-00. Data: 2026-12-08. Estação: `ESCRITORIO`.
Raiz: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.

Todos os números abaixo são **[medido]** nesta missão, com `TEMP`, `TMP` e `TMPDIR` apontados para `<RAIZ>/.workspace/tmp/mkt-final-00`.

## 1. Ambiente

| Item | Valor |
| --- | --- |
| Python | 3.15.2 |
| Sistema | Windows (Git Bash) |
| Host | `ESCRITORIO` |
| cwd | raiz do repositório |
| HEAD do checkout principal | `7f1c7ffd9d197e380c6a77a239a1a234d18bda57` (`main`, árvore suja preservada) |
| Temporários | `<RAIZ>/.workspace/tmp/mkt-final-00` |
| Worktrees registradas | 33 |

Nenhuma evidência anterior foi sobrescrita: as suítes de 18 casos foram executadas em cópias dentro de `.workspace/tmp/mkt-final-00/homolog-*`, e os arquivos `synthetic-results.json` / `regression-qoder04-results.json` de `.workspace/logs/qoder-foundation/continuity/` permanecem com as datas originais de 07/12. **[medido]**

## 2. Suíte de 42 casos — contrato novo (F22 + F24 + subcomandos novos)

Arquivo: `.workspace/logs/qoder-context/staging/tools/tests/test_qoder_continuity.py` (66.233 B, sha256 prefixo `efb6a4fb6a73225c`). `unittest`, 6 classes, 42 métodos `def test_`.

| # | Alvo | `QODER_CTX_BASE` | Testes | Falhas | Erros | Omitidos | REAL | SIMULAÇÃO | NÃO COMPROVADO | Exit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | staging | ausente | 42 | 0 | 0 | 1 | 36 | 4 | 2 | 0 |
| 2 | staging | ativo | 42 | 0 | 0 | 0 | 37 | 4 | 1 | 0 |
| 3 | ativo | ativo | 42 | 26 | 0 | 2 | — | — | — | 0 |
| 4 | candidato | ativo | 42 | 20 | 0 | 0 | — | — | — | 0 |

Execução 1 — omitido: `TestEquivalenciaESemPublicacao.test_ctx19_equivalencia`, motivo `linha de base ausente`. Mesmo omitido, o relatório próprio da suíte imprime `[PASS] CTX-19 … (NAO_COMPROVADO)`. **[medido]**

Execução 2 — reproduz `q06-GREEN.json` (42 casos, 0 falhas, 0 erros, 0 omitidos, REAL 37 / SIMULAÇÃO 4 / NÃO COMPROVADO 1). Duração 23,9 s. Evidência: `evidencia-suite-staging-com-base.txt` e `evidencia-suite-staging-com-base.json`. **[medido]**

Execução 3 — omitidos: `test_ctx19_equivalencia` (`linha de base ausente`, pois alvo e base são o mesmo arquivo) e `test_ctx14_junction_fora_da_raiz` (`confinamento nominal: junção não foi recusada (achado, não sucesso)`). Evidência: `evidencia-suite42-ativo.txt`. **[medido]**

Execução 4 — nenhuma omissão; 20 falhas. Evidência: `evidencia-suite42-candidato.txt`. **[medido]**

**Código de saída:** nas quatro execuções o processo terminou com código 0, inclusive com 26 falhas. Não há `sys.exit` no arquivo. **[medido]** Consequência: esta suíte não serve como gate por código de saída.

## 3. Suítes homologadas de 18 casos — contrato operacional

Arquivos: `.workspace/logs/qoder-foundation/continuity/synthetic_tests.py` (36.354 B) e `regression_qoder04.py` (25.056 B). A cópia de `synthetic_tests.py` do candidato é **byte-idêntica** à da foundation (`diff` vazio). **[medido]**

| Driver | sha256 (prefixo) | Sintética sem plano | Sintética com plano | Regressão sem plano | Regressão com plano |
| --- | --- | --- | --- | --- | --- |
| Ativo | `6f06639afd5e83a0` | 18/18 (REAL 17, SIM 1) | 18/18 | 18/18 (REAL 16, SIM 2) | 18/18 |
| Candidato | `29db5650de3397b0` | 17/18 | 18/18 (REAL 17, SIM 1) | 4/18 | 18/18 (REAL 16, SIM 2) |
| Staging | `86042acc84229bb7` | 17/18 | 18/18 (REAL 17, SIM 1) | 4/18 | 18/18 (REAL 16, SIM 2) |

"Com plano" = `QODER_CONTROL_PLANE` apontando para `.workspace/logs/qoder-context/staging/control-plane.example.json`.

Caso que falha sem plano: **T15 — conflito com a automação antiga**. Observado sem plano: `domainPorta: REFUSED`, `domainJobDisabled: REFUSED`, `domainSemFlags: REFUSED`, `blockingCount: null`, `problemasContrato: []`, `aquisicaoCompativel: HELD_BY_OTHER`. Com plano: `BLOCKED` / `CLEAR` / `BLOCKED` e `blockingCount` numérico, igual ao driver ativo. **[medido]**

Regressão sem plano: 14 falhas, concentradas em atestação e domínio (QA-AUTO-01 a 10, 14, 15, 16, 18). Passam sem plano: QA-AUTO-11, 12, 13, 17. **[medido]**

## 4. Testes negativos e de contorno

Executados como parte das suítes acima, todos contra o mecanismo real (processo, disco, conteúdo relido) **[medido]**:

- Recusa de estado dentro de worktree (R-01), diretório autorizado não bloqueado (R-02), cwd em worktree (R-03), diagnóstico de raiz (R-04), assinatura aninhada após normalizar `..` (R-05).
- Raiz com espaços (CTX-02), caminho absoluto histórico (CTX-03), caminho temporário fora da raiz (CTX-13), junção escapando da raiz (CTX-14).
- Histórico: evento sem `schemaVersion` recusado (H-02), campo obrigatório ausente (H-03), resultado fora do enum (H-04), enum sensível a caixa (H-05), variante discriminada (H-06), evento produtivo exige `taskId` (H-07), evento final não cita prova inexistente (H-08), hash do autor confrontado (H-09), reappend idempotente (H-10), mesmo `eventId` com payload diferente recusado (H-11), histórico legado classificado (H-12), linha corrompida não esconde vizinhas (H-13), prova mutada detectada (H-14), leitura sem trava nem posse (H-15), encerramento interrompido identificável (H-16), liberação de trava atualiza estado (H-17).
- Sintética: corrida de 8 reivindicadores na mesma trava órfã (T16), corrida release × reivindicação (T17), corrida heartbeat × reivindicação (T18), estagnação com mesma causa (T11), recuperação de circuito aberto (T12), checkpoint corrompido por escrita interrompida (QA-AUTO-17).

## 5. Distinção entre mecanismo real e simulação

A classificação é do próprio artefato e foi lida do manifesto gerado **[lido]**:

- **REAL** — o mecanismo foi exercitado de fato (processo, disco, leitura de volta). 37 de 42 no contrato novo; 17 de 18 na sintética; 16 de 18 na regressão.
- **SIMULAÇÃO** — o cenário depende do harness Qoder (agendador, sessão, TaskFlow) e foi modelado por entrada equivalente; comprova a decisão do módulo, não o comportamento interno do Qoder. 4 casos no contrato novo: CTX-04, CTX-05, CTX-09, CTX-10. Na regressão: QA-AUTO-01 e QA-AUTO-18.
- **NÃO COMPROVADO** — nenhum mecanismo disponível prova o caso. 1 caso no contrato novo: CTX-08 (revalidação de `head`/`branch` contra Git, que o driver não faz por contrato stdlib puro).

Limite declarado pelo próprio manifesto **[declarado]**: fixtures sintéticas dentro de uma única estação não comprovam portabilidade operacional entre computadores reais; provam ausência de dependência de caminho e de identidade locais, e confinamento de caminho.

## 6. Evidências gravadas

Em `.workspace/logs/mkt-final-00/`:

- `evidencia-suite-staging.txt` — 42 casos, sem linha de base.
- `evidencia-suite-staging-com-base.txt` e `.json` — 42 casos, com linha de base.
- `evidencia-suite42-ativo.txt` — 42 casos contra o ativo.
- `evidencia-suite42-candidato.txt` — 42 casos contra o candidato.
- `evidencia-staging-synthetic.txt`, `evidencia-staging-synthetic-com-plano.txt`.
- `evidencia-staging-regression.txt`, `evidencia-staging-regression-com-plano.txt`.
- `evidencia-ativo-synthetic.txt`, `evidencia-ativo-regression.txt`.
- `evidencia-candidato-synthetic.txt`, `evidencia-candidato-regression.txt`.
- `evidencia-candidato-synthetic-com-plano.txt`, `evidencia-candidato-regression-com-plano.txt`.

Fixtures temporárias (descartáveis, fora do Git): `.workspace/tmp/mkt-final-00/homolog-staging/`, `homolog-ativo/`, `homolog-candidato/`, `probe/`.

## 7. Conclusões da Etapa L

1. O contrato novo (42 casos) só é satisfeito pelo artefato de staging, e só com linha de base explícita. **[medido]**
2. O contrato homologado (18 + 18) é satisfeito por staging e candidato **apenas** com plano de controle resolvido; sem ele, ambos caem para 17/18 e 4/18. **[medido]**
3. O driver ativo satisfaz o contrato homologado sem precondição, mas falha o contrato novo (26 falhas) e não confina junção que escapa da raiz. **[medido]**
4. A suíte de 42 casos não pode ser gate por código de saída. **[medido]**
5. Não há, nesta etapa, teste que comprove portabilidade entre estações reais. **[não comprovado]**
