# R4.2 Fase I — evidências da execução (T-049)

Execução de 06–07/12/2026, sessão do driver `6e11acd0-79ab-443a-a81d-dc138aed588c`,
runId `faaee3fc-3c2a-4f8b-895e-7fb46766fe8d`, attemptId
`eb02db81-4c03-41fe-a95f-082bc995cdd9`. Worktree `.workspace/worktrees/r42`, branch
`feat/r42-presets-comerciais`, HEAD inicial `3533f6a`. A especificação e o registro completo
estão no documento versionado `docs/planejamento/R42-FASE-I.md` (commits `451c829` e `e81e658`,
push `3533f6a..e81e658` — sem PR, sem merge).

## O que foi descoberto

- A allowlist do tenant (`tenants/marca-salao/guardrails.json`, 5 entradas) **não** é o digest
  cru do checkout. Ela é o `hashNativeProject` do adaptador
  (`renderers/hyperframes/adapter/native-project.mjs:212`), que normaliza CRLF→LF nas extensões
  de `TEXT_FILE` (linha 204) e deixa JS/binário intactos. Consumido por
  `validateNativeProjectHash` (`adapter/tenant.mjs:150`) em `adapter/hf_adapter.mjs:359` — o
  gate real de `NATIVE_PROJECT_HASH_NOT_ALLOWED`.
- O `native_project_inventory` do Python (`tools/video_studio.py:923`) é cru e serve aos
  snapshots de deriva (`studio_review.py:1198`, `studio_queue.py:439/1176/1278`); não consulta
  a allowlist. Dois algoritmos convivem — a camada passou a expor **os dois**, com papel
  declarado, em vez de inventar um terceiro.
- Reprodução nesta estação (`final_evidence.mjs`, módulo compilado): `reel-v4`
  raw `11a25128…` / content `cc36aeab…`; `ns001-hf-v1` `4828a541…` / `05f2d153…`;
  `ns001-hf-v11` `51642376…` / `58e39301…`; `r41-candidato-c` `5496f905…` (iguais);
  `pc-saas-product-showcase` `c1efc9a4…` (iguais, ausente da allowlist).
- A quinta entrada (`cd733af0…`) é o `reel-v4` sob a projeção do **conteúdo commitado**
  (`blob_probe.py`), provada pelo par `vendor/gsap.min.js` 72 925 → 72 935 bytes com 10 CR e
  `git check-attr text` = `unspecified`. Procedência das entradas: `03e6a42`, `599afbb`,
  `a058e76`, `5d5338e`, `2b69d28`.

## O que foi implementado

- `platform/src/preset-integrity.ts` — `NATIVE_EXCLUDED_DIRECTORY`, `NATIVE_TEXT_EXTENSIONS`
  (espelho de `TEXT_FILE`, travado por teste que lê o adaptador), `sha256Hex`,
  `canonicalJsonText` (recusa `undefined`/`NaN`/`Infinity`/`BigInt`/função/símbolo/`Date`/
  `Map`/`Set`/circular), `paramsCanonicalSha256`, `normalizeLineEndings` (tira CR só antes de
  LF; CR isolado preserva), `nativeProjectDigest(entries, 'raw'|'content')`,
  `hashNativeProjectDirectory` (absolutorio, symlink/junction recusados por
  `realpathSync.native` + contenção por componentes, `.hyperframes` de fora, `index.html`
  obrigatório, `totalBytes`, por arquivo `rawSha256`/`contentSha256`),
  `buildPresetInstanceManifest` (nove origens de I.2; `integrityDigest` sobre o corpo sem o
  bloco de trabalho; `documentSha256` sobre tudo), `parsePresetTemplateRegistry` (recusa
  entrada ambígua, `rawSha256` só quando coincide com o conteúdo) e
  `verifyPresetInstanceManifest` (ordem fixa de verificações, `checked`/`unverified`/
  `templateAuthorization`, bloqueio por allowlist com mensagem que devolve a decisão ao titular).
- `platform/registry/preset-templates.json` — registro **descritivo** com a entrada da Fase G
  (`pc-saas-product-showcase@1.0.0`, `c1efc9a4e426…`, 19 arquivos, `registeredIn` = `a29bbf4`).
  Não é allowlist e não autoriza nada.
- `.gitattributes` — `platform/registry/*.json text eol=lf` para o registro ser o mesmo arquivo
  em qualquer estação. As regras da R4.1 ficaram intactas.
- `platform/tests/preset-integrity.test.ts` — 26 testes: canonização e ordem, recusa de formas
  instáveis, paridade byte a byte com o algoritmo do gate, gemeos LF/CRLF (conteúdo igual, cru
  diferente, binário e JS iguais), `.hyperframes` fora, symlink/junction recusados, pins das
  árvores reais (`c1efc9a4…`/`5496f905…`), entrada do registro contra a árvore real,
  allowlist preservada (as 5 hashes exatas e `c1efc9a4…` ausente), códigos de bloqueio do
  modelo (digest, registro, motor, tenant, mídia, parâmetros, deriva, allowlist, campo
  desconhecido, metadado volátil) e o caso real `PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED`.
  Dos 23 códigos do tipo, um não tem caso próprio — `PRESET_INTEGRITY_MEDIA_SET_MISMATCH` exige
  reescrever `mediaSetSha256` e recomputar o digest, e `integrityTextOf` é privado
  (`preset-integrity.ts:504`), então a adulteração cai antes em `DIGEST_MISMATCH`.
- Quatro inventários fechados atualizados (o módulo cita `hyperframes` por `.hyperframes`):
  `platform/tests/beat-plan-validation.test.ts` (`PRESET_SOURCE_FILES`),
  `platform/tests/composition-validation.test.ts` e `platform/tests/project-validation.test.ts`
  (`presetLayerBasenames`), `platform/tests/contracts/preset-schema.test.ts` (`layerFiles`).

## Gates

| Gate | Resultado |
|---|---|
| `npm run typecheck` | limpo (sem saída) |
| `node --test dist/tests/preset-integrity.test.js` | 26/26 |
| `npm test` (suíte completa) | 1112 testes, 1105 passaram, **0 falhas**, 7 pulados, exit 0 |
| `npm run --silent content:validate-preset -- --preset examples/presets/pc-saas-product-showcase.json --instance …c001.instance.json` | exit 0, 20 valores, mesmos avisos de camada externa da Fase G |
| `git diff --stat -- tenants/` | vazio — allowlist intocada |
| `python -m pytest tools/tests/test_tenant_contracts.py` | **não executado**: `No module named pytest` nesta estação (idem Fase G) |

## Correções encontradas durante a execução

- `normalizeLineEndings` descartava o LF junto com o CR (só o CR antes de LF é ruído). O bug
  fazia `contentSha256` divergir do probe Python; corrigido, as quatro hashes reproduzíveis
  bateram.
- `unverified` declarado duas vezes dentro de `verifyPresetInstanceManifest` (TS2451/TS2552);
  leitura indexada de `Buffer` sob `noUncheckedIndexedAccess` (TS2322) trocada por
  `readUInt8`/`writeUInt8`.
- Fixture CRLF que gravava `vendor/lib.js` com CR: irreal (o Git marca JS vendorizado como
  `-text`); o gemeio agora só converte os arquivos que o checkout converte.
- Teste de "mesmo conteúdo em outro diretório" assumia que o nome do projeto entra no agregado;
  não entra (o inventário é relativo à raiz do projeto, igual ao gate). Reescrito como o caso
  de fato: **conteúdo** diferente reprova, nome diferente não muda a identidade.

## Decisões e não-provas

- `rawSha256` preservado para o gate de deriva; `contentSha256` é a identidade da preset. Nada
  foi enfraquecido: nenhum hash autoadicionado, nenhuma allowlist editada, nenhum teste
  relaxado.
- Não executado aqui: Linux, render, e a ligação do manifesto ao envio da fila (Fases J/K).
  Nenhuma aprovação visual, editorial ou comercial foi declarada.
- Pendências registradas em `docs/planejamento/R42-FASE-I.md` §9 (incl. decisão do titular sobre
  `c1efc9a4…` e sobre o pin `-text` do `reel-v4`).

## Correção de 07/12/2026 (passe de revisão, commit `882eb0d`)

Este log preserva a narrativa da execução; as duas frases abaixo continuam válidas como registro
do que foi feito na hora, mas **estavam factualmente erradas** e foram corrigidas no documento
versionado (`docs/planejamento/R42-FASE-I.md` §7 e §10). Detalhe operacional em
`runs/2026-12-07T0146Z-CORRECOES-autorizadas-I-J.md`.

- Linha 58 acima ("Dos 23 códigos do tipo … `integrityTextOf` é privado … a adulteração cai antes
  em `DIGEST_MISMATCH`"): contagem errada (18 códigos de falha + 5 de `unverified` = 23) e
  alcançabilidade errada. Com `canonicalJsonText` e `sha256Hex` exportados, re-assinar os dois
  digests de um corpo adulterado é trivial — e é o que um fluxo compilado a partir da camada faz.
- Linhas 71-72 acima ("26/26", "1112 testes, 1105 passaram"): medição da época, mantida como
  histórico. Hoje: **27/27** na camada e **1138/1131/0/7** na suíte completa (Fase J somou 25
  testes de catálogo; esta correção somou 1).
- Mudança de comportamento adicionada nesta revisão: `verifyPresetInstanceManifest` **não aceita
  mais `rawSha256` como credencial de allowlist**. A linha 93 acima já dizia que `contentSha256` é
  a identidade da preset; o código estava atrás do documento e do gate de runtime. Restrição, não
  relaxamento: as 5 entradas da allowlist continuam cobrindo os 4 projetos por projeção de
  conteúdo, `c1efc9a4…` segue fora e `git diff -- tenants/` segue vazio.

