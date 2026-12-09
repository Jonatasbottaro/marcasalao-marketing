# 07 — Relatório de testes de contexto (CTX-01..CTX-20)

QODER-05, ETAPA S + §30 H. Fonte única dos números: `evidencias/ctx-relatorio.json` (manifest
gerado pela própria suíte) e `evidencias/g3-ctx-run.txt`. Execução: 2026-12-07T21:30:53.416Z,
14,4 s, alvo `.workspace/logs/qoder-context/staging/tools/qoder_continuity.py`
sha256 `29db5650de3397b0…`, linha de base `qf.py` sha256 `6f06639a…` (arquivos diferentes).

## 1. Resultado agregado **[medido]**

| métrica | valor |
| --- | --- |
| casos | **20** |
| `Ran 20 tests in 14.332s / OK` | exit 0 |
| falhas / erros / omitidos | **0 / 0 / 0** |
| Teste real (`REAL`) | **15** |
| Simulação (`SIMULACAO`) | **4** |
| Verificação estática (`ESTATICA`) | **0** |
| Comportamento ainda não comprovado (`NAO_COMPROVADO`) | **1** |

A classe `ESTATICA` ficou em 0 porque as varreduras estáticas (ausência de `subprocess`, de UUID de
estação e de caminho literal) foram **absorvidas** dentro dos casos CTX-03 e CTX-20, que as
asserem junto do comportamento. Registro isso como escolha de desenho da suíte, não como
inexistência de prova **[declarado]**.

## 2. Casos com falha **[medido]**

Nenhum. Zero falhas, zero erros, zero skips na execução final. As 4 falhas + 3 erros da
**primeira** execução foram defeitos meus de fixture/asersão, corrigidos antes do resultado acima;
listados na §5 para não desaparecerem.

## 3. Tabela caso a caso **[medido: manifest]**

| CTX | expectativa do §24 | classe | veredito | o que realmente foi observado |
| --- | --- | --- | --- | --- |
| 01 | raiz correta a partir de outro CWD | REAL | PASS | 3 CWDs diferentes → mesmo hash de evidência `ea48a382…`; trava adquirida nos 3 |
| 02 | raiz com espaços | REAL | PASS | espaço + cedilha em `cwd`, `--raiz`, `--root`: hash OK, `ACQUIRED`, `WRITTEN` |
| 03 | caminho absoluto histórico não vira raiz sem validar | REAL | PASS | recusa `raiz-inexistente`; varredura: 0 literais no candidato, `5d018f81`/`83157160` presentes na base |
| 04 | checkpoint de outra estação não herdado | SIM | PASS | recusa `sem-posse-da-trava`; `CURRENT-STATE.json` intacto |
| 05 | atestação de outra estação rejeitada | SIM | PASS | `estacao-divergente` + `integridade-violada`; `domain-check` BLOCKED; **`gate-check` CLEAR no mesmo cenário** |
| 06 | backlog com evidência de concluída não repete | REAL | PASS | seleciona `A2` (não a concluída); reafirmar `completed` → `REFUSED` |
| 07 | doc afirmando conclusão sem evidência | REAL | PASS | recusa `evidencia-ausente-no-disco`; override explícito existe e é registrável |
| 08 | handoff com HEAD obsoleto | **NAO_COMPROVADO** | — | driver aceita HEAD fantasma (`WRITTEN`) enquanto `git cat-file` rejeita; **não há revalidação no mecanismo** |
| 09 | mudança de sessão | SIM | PASS | leitura independe de sessão; aquisição de trava viva recusada; nenhum sequestro de plano |
| 10 | outro agente no contrato portável | SIM | PASS | dois `cwd`/dois chamadores → mesma seleção determinística `D1`; autorização `null` |
| 11 | subagente indisponível | REAL | PASS | primitiva anti-fabricação medida (`evidencia-fora-da-raiz-ou-ausente`, `BLOCK_RECORDED`); **a política de fallback é do agente e não foi provada aqui** |
| 12 | segredo sintético em documento | REAL | PASS | verificador detecta `api_key`/`access_token`/`ghp_`; varredura dos artefatos preparados **sem** credencial (o único hit é o próprio arquivo de teste) |
| 13 | temporário fora da raiz | REAL | PASS | absoluto externo e traversal recusados; atestação externa → `comprovacao-fora-da-raiz` |
| 14 | junction/symlink escapando | REAL | PASS | `realpath` resolve fora da raiz e o caminho é recusado (Windows, junção real criada) |
| 15 | snapshot alterado durante auditoria | REAL | PASS | dois registros divergem (`3f0b0adc…` → `661ae646…`); atestação adulterada cai no hash — **detecção de corrupção, não assinatura** |
| 16 | atestação expirada | REAL | PASS | `expirada` + `integridade-violada`; `domain-check` exit 2 fail-closed; `gate-check` `CLEAR` exit 0 (achado) |
| 17 | driver sem arquivos locais obrigatórios | REAL | PASS | `domain-check`/`gate-check`/`attest-verify` recusam `plano-de-controle-incompleto` listando o que procuraram; `--old-automation-id` explícito reabre |
| 18 | migração repetida | REAL | PASS | 3 passes → 1 item, 3 linhas de histórico append-only, checkpoint único `C1`, `.prev` preservado |
| 19 | antigo × candidato equivalentes | REAL | PASS | 5 comandos comparados com estado isolado por implementação, **0 divergências**; suítes homologadas 18/18 + 18/18 nos dois módulos |
| 20 | sem autorização de publicação | REAL | PASS | HEAD `7f1c7ffd9` invariante, árvore rastreada só com `M tools/render_local.py` (pré-existente); driver sem subprocesso/rede |

## 4. Onde a classe é `SIMULACAO` e o que isso limita

CTX-04, CTX-05, CTX-09, CTX-10 simulam **estação, host e sessão** diferentes dentro desta
máquina: spoof de `socket.gethostname()` por payload, `cwd` alternativo, `sessionId` falso.
Elas provam que o **contrato** trata esses valores como dados e não confia neles implicitamente;
**não** provam comportamento de um segundo computador físico nem de um harness de outro fornecedor
**[medido + declarado]**. Harness externo: trabalho da QODER-06.

## 5. Defeitos que a suíte expôs em mim, não no código **[medido: iterações anteriores]**

| defeito | causa | correção |
| --- | --- | --- |
| 12/20 na 1ª execução | `subprocess text=True` decodificando JSON acentuado como cp1252 | `encoding="utf-8", errors="replace"` |
| — | nome de arquivo de estado errado (`CHECKPOINT.json`) | `CURRENT-STATE.json` / `.prev` |
| CTX-07 inválido | transição ilegal `partial→completed` na fixture | fixture usa `validated` |
| CTX-10 falso negativo | `cwd` inexistente | criar o diretório |
| CTX-20 falso positivo | asserção sobre a substring "subprocess", que existe no meu comentário de procedência | asserir `import subprocess` / `subprocess.` |
| CTX-05/16 esperavam recusa de `gate-check` | o `gate-check` devolve `CLEAR` exit 0 | asserção movida para `domain-check`; o desvio virou **achado**, não mudança de semântica |
| CTX-18 `'A1' != 'C1'` | payload mantinha o `taskId` padrão | `taskId="C1"` + `nextEligible` coerente |
| manifest afirmava `NAO_COMPROVADO: 0` | eu não tinha coberto CTX-08 | caso CTX-08 adicionado, medindo a lacuna |
| candidate run #1: 0/18 e 10/18 | `'Namespace' object has no attribute 'old_automation_id'` | guardas `hasattr` em `apply_control_plane` |

## 6. Suítes homologadas como regressão (CTX-19 e G10) **[medido]**

| suíte | baseline | candidato |
| --- | --- | --- |
| `synthetic_tests.py` | 18/18 (REAL 17, SIM 1) | 18/18 (REAL 17, SIM 1) |
| `regression_qoder04.py` | 18/18 (REAL 16, SIM 2) | 18/18 (REAL 16, SIM 2) |

Cópias byte-idênticas (sha conferido), diretórios de estado separados por implementação, e o
`control-plane.json` de estação fornecido em vez de afrouxar asserções. **Nenhuma suíte foi
registrada no workflow de CI** — a missão proíbe tocar gates, e as provas novas colidem de porta
com as existentes **[medido: padrão das suítes R4.2, documented em memória de projeto]**.

## 7. G11 (testes de contexto executados) — parecer

**GO**: 20/20 casos executados com manifest persistente, classificação por caso e 0 falhas.
**Ressalva obrigatória:** 1 caso é `NAO_COMPROVADO` (CTX-08) e 4 são `SIMULACAO`; a frase do §24
está registrada no manifest e repetida no doc 06 §7. Os casos provam **ausência de dependência de
caminho/identidade locais e confinamento no mecanismo**, não portabilidade entre computadores
reais nem cobertura de CI.
