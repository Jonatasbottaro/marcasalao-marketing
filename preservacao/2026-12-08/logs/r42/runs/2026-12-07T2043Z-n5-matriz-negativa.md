# R4.2 — N.5 matriz negativa de campo (evidência do run QODER-03)

- Data UTC: 2026-12-07T20:43Z · sessão `04af0b22-a1ad-4038-b980-680979eca2c8` · run `2c4ef675-5571-4a0c-bf5d-3698da4f300b`
- `<RAIZ>`: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
- Worktree do trabalho: `.workspace/worktrees/r42` (branch `feat/r42-presets-comerciais`, HEAD `1b2cdbe`)
- Trava: adquirida 20:20:30Z com `taskId: Q03 — N.5 testes negativos de campo`; heartbeats 20:20:34Z, ~20:31Z, ~20:43Z **[medido]**

## 1. Estado da tarefa no início do run

`backlog-next` devolveu `Q03 — N.5 testes negativos de campo` (P0, `authorization: autonomous`,
dependência `Q03 — N.0` completed). **[medido]** `backlog-validate` = VALID (43 itens). **[medido]**
Transição `partial → running` aceita. **[medido]**

O próximo passo declarado do item tinha duas metades: a asserção `realType ↔ extensão` (fechada
neste run, §2) e a matriz dos dez cenários (§3).

## 2. A-04 corrigido — validador fortalecido, não enfraquecido

O achado A-04 estava vivo: `preset-media-verify.ts` comparava a extensão apenas contra o conjunto
aceito do tipo e calculava `realType` pelos bytes sem nunca confrontá-lo com a extensão. Um JPEG
nomeado `.png` passava. **[medido — leitura do código na ponta `1b2cdbe`]**

Correção (3 arquivos na worktree, nada commitado):

- `platform/src/preset-media-verify.ts`: código estável novo `PRESET_MEDIA_SUBTYPE_MISMATCH` e a
  tabela `PRESET_MEDIA_SUBTYPE_EXTENSIONS` (`png → [.png]`, `jpeg → [.jpg, .jpeg]`,
  `webp → [.webp]`); a recusa é emitida depois de identificar o subtipo real e antes da leitura de
  dimensões, com mensagem `Bytes de <arquivo> sao <subtipo>; a extensao "<ext>" nao declara esse subtipo.`
- `platform/tests/preset-media-verify.test.ts`: caso `A-04: subtipo farejado e amarrado a extensao —
  JPEG nomeado .png e recusado`, com três disfarcamentos (JPEG→`.png`, PNG→`.jpg`, WebP→`.png`) e um
  controle coerente (JPEG→`.jpeg`) que continua passando, para provar que a asserção não virou
  recusa universal.
- `tools/ci_studio_preset_negative_proof.py`: novo, a matriz da §3.

Nenhuma asserção existente foi removida ou enfraquecida; allowlist, registro, templates, definições
e `guardrails.json` ficaram intocados (§4). **[medido]**

## 3. A matriz dos dez cenários

Arquivo: `tools/ci_studio_preset_negative_proof.py`. Executado em primeiro plano:

```
python tools/ci_studio_preset_negative_proof.py --port 8812
```

`TEMP`/`TMP`/`TMPDIR` apontados para `.workspace/tmp/q03-n5-tmp` dentro de `<RAIZ>`. **[medido]**

A base de todas as mutações é uma instância **real** criada pela rota oficial
(`/api/projects/create` → `/api/presets/use` com o preset `pc-saas-product-showcase@1.0.0`): o
painel gravou `revision=1`, `lastValidation.valid=true`, `exitCode=0`, 9 valores. **[medido]** Sem
essa linha de controle as instâncias sintéticas de CLI seriam adivinhação.

Quatro autoridades reais, cada uma no seu domínio:

| # | cenário (§18 N.5) | rota oficial `/api/presets/use` · `/api/works/preset` | CLI `validate-preset` · `preset-catalog` | camada física `verifyPresetMediaFiles` | camada de integridade `hashNativeProjectDirectory` |
| --- | --- | --- | --- | --- | --- |
| 1 | campo obrigatorio vazio | `PRESET_INSTANCE_INVALID` — "Titulo principal: campo obrigatorio." | `PRESET_INSTANCE_REQUIRED_VALUE_MISSING` | — | — |
| 2 | texto longo demais | `PRESET_INSTANCE_INVALID` — "tem 40 caracteres, o limite e 20." | `PRESET_INSTANCE_VALUE_TOO_LONG` | — | — |
| 3 | midia ausente | `PRESET_INSTANCE_INVALID` — "captura-principal: midia obrigatoria" | `PRESET_INSTANCE_MEDIA_SLOT_MISSING` | `PRESET_MEDIA_FILE_MISSING` | — |
| 4 | formato incorreto | `PRESET_INSTANCE_INVALID` — "mp4 e do tipo video; este espaco aceita image" | `PRESET_INSTANCE_MEDIA_TYPE_NOT_ACCEPTED` | `PRESET_MEDIA_EXTENSION_MISMATCH` (.gif) | — |
| 5 | arquivo invalido | **ACEITOU** (lacuna) | **ACEITOU** (lacuna) | `PRESET_MEDIA_TYPE_MISMATCH` + `PRESET_MEDIA_SUBTYPE_MISMATCH` (A-04) | — |
| 6 | id de preset inexistente | `PRESET_NOT_FOUND` 404 | catálogo: exit 2 "preset ... nao esta instalada no catalogo" | — | — |
| 7 | versao incompativel | `PRESET_VERSION_NOT_FOUND` 404 | `PRESET_INSTANCE_VERSION_MISMATCH` | — | — |
| 8 | projeto modificado indevidamente | `PRESET_INSTANCE_DRIFT_DETECTED` — "mudou fora do editor desde o ultimo salvamento" | catálogo: `integrity.authorization=not-allowlisted` | — | hash recalculado `c1efc9a4e426c39d…688a` (19 arquivos) ausente da allowlist |
| 9 | tenant incompativel | `PRESET_TENANT_MISMATCH` | `PRESET_INSTANCE_TENANT_MISMATCH` | — | — |
| 10 | caminho de midia nao autorizado | `PRESET_INSTANCE_INVALID` — "caminho de midia fora da raiz do projeto"; e no sub-caso de origem: "origem \"foto-externa\" nao admitida" | `PRESET_INSTANCE_MEDIA_PATH_INVALID` | `PRESET_MEDIA_PATH_INVALID` + `PRESET_MEDIA_ORIGIN_NOT_ALLOWED` | — |

Contagem do run: **29 linhas, 27 recusas medidas, 2 aceitações registradas como lacuna**. **[medido]**
Saída: `q03 n.5 matriz negativa ok`, exit 0.

Cada recusa de rota foi acompanhada da conferência `os.path.isdir(.workspace/studio/works/<workId>)`
depois do 400/404: **`False` em todas** — nenhuma recusa deixou trabalho no disco. **[medido]**
A única requisição que deixou trabalho foi a que foi **aceita** (`q03n-arquivo-invalido`), o que é
parte da lacuna 5, não um resíduo esquecido. **[medido]**

### Linhas de controle e de limpeza

- `hashes` antes == depois (definição `aea8619d…`, registro `850de14c…`, `guardrails.json`
  `39cbe533…`, árvore do template `6d4d300f…`): a matriz não escreveu em arquivo versionado. **[medido]**
- Limpeza: nenhum `q03n-*` nem pasta temporária da matriz permaneceu; o script afirma isso no
  `finally` e imprime `q03 n.5 limpeza confirmada`. **[medido]**
- O hash canônico do projeto nativo recalculado pela camada de integridade é
  `c1efc9a4e426c39d766728ba81d296c570e60f4681eb370ea57f37a6669b688a` — casa com o valor já registrado
  na Fase K e continua fora das 5 entradas de `nativeProjectSha256Allowlist`. **[medido]**
  Acrescentá-lo é decisão do titular; a matriz só mede. **[declarado]**

## 4. Lacunas e achados novos (registados, não aprovados)

1. **Cenário 5 não é recusado pela rota nem pelo contrato.** **[medido]** A rota oficial só
   confere extensão e existência (`_slot_projection`), e a CLI da platform documenta
   "nao abre midia". A recusa por bytes existe apenas na camada física compilada — que **não tem
   chamada em produção** (confirmado por leitura: nenhum módulo de rota importa
   `preset-media-verify.js` nem `preset-integrity.js`). **[medido]** Consequência prática: um
   `lixo.png` de texto puro foi aceito pela rota e virou trabalho. Fechar isso exige plugar a camada
   física no fluxo de aplicação, o que é decisão de escopo do titular, não desta tarefa. **[declarado]**
2. **Mensagem duplicada e contraditória no campo longo.** No cenário 2 a rota devolve
   *"Titulo principal: campo obrigatorio. … Titulo principal: tem 40 caracteres, o limite e 20."*
   Causa lida, não inferida: `check_submission` só guarda em `values` o campo cujo
   `_validate_value` passou (`studio_presets.py:742-743`), e depois trata como ausente todo campo
   obrigatório fora de `values` (`:744-748`) — então a mesma falha é relatada duas vezes, uma delas
   como se o campo estivesse vazio. **[medido por leitura + resposta da rota]** A recusa está certa
   (bloqueia, código próprio); o defeito é de qualidade da mensagem ao operador. Deixo sem código
   novo: a triagem de numeração (A-06 ou outro) pertence ao titular. **[declarado]**
3. O catálogo expõe o preset com `integrity.authorization = not-allowlisted`, coerente com o hash
   recalculado da camada de integridade. **[medido]** Não é defeito novo: é o estado já declarado na
   Fase K, agora corroborado por uma segunda autoridade.

## 5. Testes e gates

| comando | HEAD | escopo | casos | aprovados | falhas | skips | duração | exit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `python tools/ci_studio_preset_negative_proof.py --port 8812` | `1b2cdbe` | matriz N.5 (1 script novo) | 29 linhas | 27 recusas + 1 controle | 0 | — | ~95 s **[medido]** | 0 |
| `npm test` (em `platform/`) | `1b2cdbe` | suíte node --test após `tsc` | 1139 | 1132 | 0 | 7 | 16,65 s internas / 24 s relógio | 0 |
| `python tools/run_tests.py --fast` | `1b2cdbe` | banda `fast`, 36 módulos | 555 | 552 | 0 | 3 | 353,5 s | 0 |

`npm test` subiu de 1138 para 1139 casos com o novo teste A-04, mantendo 0 falhas e os mesmos
7 skips. **[medido]** A banda `fast` permaneceu 555/0/0/3 em 36 módulos, igual à Fase M — sinal de
que nem o validador fortalecido nem o script novo quebraram contrato existente. **[medido]**

"Módulo não é caso de teste": as 36 unidades da banda `fast` somam 555 casos; registro as duas
grandezas separadamente. **[declarado]**

Saída bruta da banda `fast` preservada em `.workspace/logs/r42/runs/fast-n5-0712.txt`. **[medido]**

## 6. Cobertura ausente (não é aprovação)

- O cenário 8 foi provado no painel do Studio (deriv de instância) e no catálogo/integridade
  (projeto nativo). **Não** foi provado em `verifyPresetInstanceManifest` ponta a ponta, porque essa
  função também não tem chamada de produção; o teste unitário dela já existe na platform. **[declarado]**
- Nenhum cenário de render foi executado: a tarefa não pede render, e o teto de 90 min não foi
  tocado. O script importa o preset cujo `exportState` continua bloqueado pela allowlist do tenant
  (decisão do titular). **[declarado]**
- O `tools/ci_studio_preset_negative_proof.py` **não** foi ligado ao workflow de CI nem a
  `tools/run_tests.py`: as provas de Studio usam portas fixas e colidiriam com a banda paralela, e
  ligar suítes ao CI é decisão de escopo. Fica como prova de 1-clique, no mesmo padrão dos scripts
  das Fases K/L/M. **[declarado]**

## 7. Estado final dos arquivos

Worktree `feat/r42-presets-comerciais`, `git status --short`:

```
 M platform/src/preset-media-verify.ts
 M platform/tests/preset-media-verify.test.ts
?? tools/ci_studio_preset_negative_proof.py
```

Nada commitado, nada enviado: sem commit, PR e merge isto é **validação de estação**, não
integração. **[declarado]** A decisão de commitar é do titular.

Desvio declarado: durante a medição da duração da banda `fast` escrevi dois arquivos descartáveis de
timestamp em `/tmp` (mapeado pelo Git Bash para a pasta temporária do usuário, fora de `<RAIZ>`), e
os removi em seguida. Nenhum artefato do projeto ficou lá; a medição de duração em si é o conteúdo
da §5. **[medido — remoção confirmada por `ls`]**
