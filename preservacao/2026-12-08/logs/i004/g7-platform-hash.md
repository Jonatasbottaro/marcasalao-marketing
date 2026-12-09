# I-004 / Auditoria #47 — G7 pin dependente de plataforma (falha real no CI ubuntu)

Data: 2026-12-02 (UTC). Operação I-004, tarefa 4. Somente leitura + simulação local; nenhum código alterado.

## Falha observada no GitHub

- PR #47 head `58b3baf` — workflow `hyperframes-validation` (dispatch manual run 46936484118):
  - `windows-latest · HyperFrames 0.9.103`: **success** (job 143659415647)
  - `ubuntu-latest · HyperFrames 0.9.103`: **failure** (job 143659417000)
- Step 11 "Confinamento de caminhos e referencias (RIP-01/RIP-03)":
  - `not ok 16 - HF-006 G7: projeto nativo NS-001 HF v1 esta pinado na allowlist do tenant`
  - `error: 'hash do projeto nativo mudou sem nova revisao: 8a9dfe86e284875a03ee6484889e810f50bc445ebd55ed349d253bf8d578e03a'`
- Log completo: `.workspace/logs/i004/hf007-ubuntu-fail.log`

## Causa raiz (reproduzida localmente, worktree i004-e2e @ 58b3baf)

1. `renderers/hyperframes/adapter/native-project.mjs`:
   - `TEXT_FILE = /\.(?:html?|css|json|txt|md|svg|xml|webmanifest)$/i` — **não inclui `.js`**.
   - `hashPayload` só normaliza CRLF→LF para arquivos que casam com TEXT_FILE; os demais entram com bytes crus.
   - `vendor/gsap.min.js` é blob LF no Git; com `core.autocrlf=true` (estação Windows) o checkout materializa CRLF (confirmado: `GSAP has CR: true`, 72935 bytes).
2. `.gitattributes` não cobre `renderers/hyperframes/compositions/**` (check-attr: text/eol unspecified).
3. O pin da allowlist (`tenants/marca-salao/guardrails.json`, terceiro hash `05f2d153…`) foi computado no checkout Windows (CRLF).
4. Simulação local (`hash-sim.py`, algoritmo idêntico ao hashNativeProject):
   - gsap CRLF cru → `05f2d153a862a6a38c4ff425997b8d9d554c2df481e6bd4e332a3dea813f25e1` (= pin; hash local real idem, fileCount 21)
   - gsap normalizado LF → `8a9dfe86e284875a03ee6484889e810f50bc445ebd55ed349d253bf8d578e03a` (**exatamente** o hash do erro no ubuntu)
5. O checador de vendor `GSAP_SHA256` aceita as duas variantes (LF c3a03a… / CRLF 4408f4…), mas o hash de projeto não normaliza `.js` — inconsistência entre as duas camadas.

## Classificação

**Falha real de código da PR #47** (não ambiental): o gate G7 reprova em qualquer checkout LF (ubuntu CI, e estações com autocrlf=false/input). Bloqueante para integração da #47 enquanto o gate HF ubuntu estiver vermelho.

## Correções possíveis (para a sessão autora; NÃO aplicadas nesta operação)

- A: incluir `js|mjs|cjs` em TEXT_FILE no hashPayload (normalização universal de texto); ou
- B: adicionar `renderers/hyperframes/compositions/** text eol=lf` ao .gitattributes (bytes estáveis entre estações, precedente R002); ou
- C: pinar ambas as variantes na allowlist (menos robusto; perpetua a divergência).

Qualquer correção muda o SHA da #47 e reabre os checks — exige nova autorização e reauditoria.

## Evidências

- `.workspace/logs/i004/hf007-ubuntu-fail.log` (log do job)
- `.workspace/worktrees/i004-e2e/.workspace/tmp/i004-e2e/hash-sim.py` (simulação)
- Saída local: LOCAL 05f2d153… fileCount 21; force_lf_js=True → 8a9dfe86…