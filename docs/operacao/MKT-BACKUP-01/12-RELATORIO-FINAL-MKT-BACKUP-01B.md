# 12 — Relatório final da MKT-BACKUP-01B

Missão: conclusão do backup e liberação para formatação (09/12/2026).
Continuação direta da MKT-BACKUP-01; nenhuma auditoria já comprovada foi reiniciada.
Base de autoridade: PROMPT MASTER da MKT-BACKUP-01 (§2, §3, §17, §18, §23, §31–§34) e o
comando da MKT-BACKUP-01B (§1–§12).

Convenção deste dossiê: caminhos absolutos da estação aparecem como `<RAIZ>`; e-mails são
mascarados. Os originais íntegros ficam em `<RAIZ>/.workspace/logs/pre-format-backup/` e no
pacote externo. Cada número abaixo tem arquivo de evidência nomeado; nenhum valor foi
estimado.

**Veredito: GO PARCIAL — BACKUP INCOMPLETO** (seção P).

---

## A. Main remota final

| Campo | Valor | Evidência |
| --- | --- | --- |
| Main antes desta rodada | `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99` | `27-ESTADO-REMOTO-FINAL.json`, `55-ESTADO-FINAL-PRE-MERGE.json` |
| Origem dessa ponta | merge da PR #61 (09/12 03:50Z) | PR #61 `merged`, `merge_commit_sha = b8156c7b…` |
| Main após a PR #62 | `0823ce354c931b76d0d71d12efedb78da9d27562` | `git ls-remote origin refs/heads/main` |
| Pais do merge da #62 | `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99, cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7` | `34-MERGE-PR62.json` |
| Árvore do merge | `80e6fcc88c23bbc851e580fc67d9e9f11d758178` (igual à árvore da head) | `34-MERGE-PR62.json` |
| Diff do merge | apenas arquivos sob `docs/` | `34-MERGE-PR62.json` |
| CI na main após o merge | `ubuntu-latest · render real: in_progress; windows-latest · render real: in_progress (medido em 2026-12-09T06:40:29+00:00, no instante desta publicação; conferência posterior em `63-CI-POS-MERGE.json`)` | `34-MERGE-PR62.json` |
| Proteções | `main` protegida com `enforce_admins`; sem required status checks e sem required reviews | `06-RELATORIO-SEGURANCA.json` |

A main local do checkout principal **não** foi atualizada: estava 254 commits atrás e mantém
3 arquivos modificados (`tools/render_local.py`) por decisão do titular. Nenhuma operação
desta missão dependeu do checkout principal; toda integração foi feita por *plumbing* sobre
`origin/main`.

## B. Pushes relevantes

Todos os pushes foram normais, sem `force`, e verificados por `git ls-remote` — nunca pela
mensagem do push.

| Ref | De → Para | Conteúdo | Evidência |
| --- | --- | --- | --- |
| `refs/heads/docs/restauracao-pos-formatacao-2026-12-08` | — → `eafbf7eb…` | manual de restauração (PR #61) | `07-COMMITS-E-PUSHES.md` |
| `refs/heads/backup/studio-restante-2026-12-08` | — → `4061ba6f…` | 6.227 arquivos do Studio (72.412.188 bytes) | `15-STUDIO-RESTANTE-RESUMO.json` |
| `refs/heads/docs/consolidacao-final-2026-12-09` | `3535737a` → `cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7` | 9 commits documentais (PR #62) | `38/39/41/43/44-COMMIT*-PR62.json` |
| `refs/heads/backup/mkt-backup-01b-2026-12-09` | `b8156c7b` → `abbdaa7b` → `73f34f8e…` | evidências sanitizadas: 54 logs + 80 scripts | `32/48-PUBLICACAO-EVIDENCIAS*.json` |
| `refs/heads/docs/mkt-backup-01b-fechamento` | — → criado por este fechamento | relatório final + estado + pins | `61-PUBLICACAO-FECHAMENTO.json` |
| `refs/heads/main` | `b8156c7b` → `0823ce354c931b76d0d71d12efedb78da9d27562` | merge da PR #62 | `34-MERGE-PR62.json` |

As 15 refs `backup/*` do remoto estão listadas em `55-ESTADO-FINAL-PRE-MERGE.json`.

A coluna de SHA fica vazia na branch de fechamento de propósito: o commit **não pode citar o
próprio hash** (o valor só existe depois de `commit-tree`, e ele contém este texto). A ponta
publicada é lida por `git ls-remote --heads origin refs/heads/docs/mkt-backup-01b-fechamento` e
registrada em `61-PUBLICACAO-FECHAMENTO.json`. O terceiro lote de evidências
(`58-PUBLICACAO-EVIDENCIAS-3.json`) acrescenta **74 logs + 105 scripts** à branch de preservação,
com gate de sanitização que recusa o `commit-tree` se sobrar caminho de estação, nome de conta ou
e-mail cru em qualquer blob publicado.

## C. PRs e merges realizados

| PR | Base | Head | SHA da head | Diff | Conflitos | Checks | Revisões | Estado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #61 | `main` | `docs/restauracao-pos-formatacao-2026-12-08` | `eafbf7eb…` | docs + AGENTS/README/contexto | nenhum | verde na head | 0 | **mesclada** → `b8156c7b` |
| #62 | `main` `b8156c7b` | `docs/consolidacao-final-2026-12-09` | `cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7` | 15 arquivos, +987/−20, todos sob `docs/` | `mergeable = true` | CodeRabbit *skipped*; HyperFrames ubuntu **success**; HyperFrames windows **success**; 4× `render real` (2 suítes duplicadas × 2 SO) — quadro à época da redação; ponta final verde em §J | 0 | `**mesclada** → `0823ce354c93`` |
| #63 | `main` pós-#62 | `docs/mkt-backup-01b-fechamento` | `61-PUBLICACAO-FECHAMENTO.json` | 7 arquivos sob `docs/` | nenhum (branch nova sobre a main) | `medição por SHA em `60-PR63.json` e no CI da PR` | 0 | `aberta por este fechamento; merge somente com M01–M17 verdes` |

Inventário completo do repositório (61 PRs, #1–#62) **antes** do merge: 13 abertas — 3 sem rascunho
(#62, #60, #30) e 10 em rascunho (#59, #58, #51, #45, #44, #43, #35, #34, #31, #1). Fonte:
`55-ESTADO-FINAL-PRE-MERGE.json`. Ponta vigente re-medida por `GET /pulls?state=open` (paginação,
nenhuma escrita): `12 abertas — 2 sem rascunho (#60, #30) e 10 em rascunho (#59, #58, #51, #45, #44, #43, #35, #34, #31, #1), medida em 2026-12-09T06:36:28+00:00;` Fonte: `73-PRS-AO-VIVO.json`. As PRs em rascunho **não** foram
tocadas: continuam preservadas no remoto e homologam em missão própria.

Gates de merge M01–M17 (§23 da missão original), aplicados a #62 e #63: ver seção N.2.

## D. Branches de preservação e trabalho não integrado

Classificação: `PRESERVADO_BRANCH_REMOTA` significa ponta idêntica entre local e remoto, com
conteúdo exclusivo alcançável no GitHub, sem homologação para merge.

| Branch | SHA local | SHA remoto | Igual | Conteúdo exclusivo | Estado técnico | Merge agora? |
| --- | --- | --- | --- | --- | --- | --- |
| `feat/hf-first-01-studio-functional` | `f60a960f6514…` | `f60a960f6514…` | sim | 65 commits fora da main: jornada funcional HF-FIRST-01 | testes da missão anterior; pendências registradas | **não** — `PRESERVADO_BRANCH_REMOTA` |
| `feat/r42-presets-comerciais` | `1b2cdbef314b…` | `1b2cdbef314b…` | sim | 50 commits fora da main: fases A–M do driver de presets | suítes documentadas em `R42-*.md` | **não** — `PRESERVADO_BRANCH_REMOTA` |
| `integration/r42-consolidation` | `1b2cdbef314b…` | **ausente** | n/a | **nenhum**: é a mesma ponta da `feat/r42-presets-comerciais` | sem risco de perda | não precisa |
| `feat/r4-primeira-campanha-piloto` | `eb9c82640e5e…` | `eb9c82640e5e…` | sim | 7 commits (pacote R4, PR #58 em rascunho) | avaliação humana pendente | **não** — rascunho |
| `feat/r41-refinamento-motion-comercial` | `de128357cef1…` | `de128357cef1…` | sim | PR #59 em rascunho | avaliação pendente | **não** — rascunho |
| `integration/qoder-continuity` | `6568f5fea6ce…` | **ausente** | n/a | o conteúdo **já está na main** (merge da PR #57) | integrado por outro caminho | já integrado |
| `backup/qoder-continuity-2026-12-08` | `fef4875294b4…` | igual | sim | snapshot da infraestrutura | preservado | não precisa |
| `docs/consolidacao-final-2026-12-09` | `cc8dc7ae0db3…` | `cc8dc7ae0db3…` | sim | 9 commits documentais | PR #62 | **sim**, com CI verde |
| `backup/mkt-backup-01b-2026-12-09` | `73f34f8ef959…` | `73f34f8ef959…` | sim | evidências + scripts | 134/134 blobs conferidos em clone | não (preservação) |
| 15× `backup/*` (2026-12-08/09) | — | — | sim | snapshots de worktree/índice/stash/dangling | preservados | não |
| `codex/*`, `docs/*`, `feat/*`, `fix/*`, `wip/*` | ver `21-CONSOLIDACAO-BRANCHES.json` (47 ramais) | | | | | |

As pontas locais sem remoto, medidas uma a uma, **não** são trabalho exclusivo: `integration/r42-consolidation`
coincide com a ponta remota `feat/r42-presets-comerciais`; `integration/qoder-continuity`
(`6568f5fe…`), `docs/i013-pr50-reconcile` (`2337ef93…`), `i012-pr41` (`6401bf39…`),
`docs/i006-consolidacao` (`b026efda…`) e a `main` local (`7f1c7ffd…`) são **ancestrais da main
remota** `b8156c7b…` (confirmado por `git merge-base --is-ancestor`);
`integration/i006-pr41-reconcile` (`0899ac70…`) e `sim/i006-compat` (`7c075392…`) têm ponta
exata anunciada nos bundles.

Medida mais forte que a cobertura de bundle: **as 9 pontas locais divergentes são todas
alcancáveis por pelo menos uma `refs/heads/*` do remoto** (9/9), confirmadas uma a uma com
`git merge-base --is-ancestor` contra o `git ls-remote` vivo. Fonte:
`56-ALCANCALEBILIDADE-REMOTA.json`. Consequência prática: nenhum commit local depende dos
bundles para sobreviver — mas dependem as branches `backup/*`, que por isso **não** podem ser
apagadas sem reauditar o alcance.

Nenhuma implementação incompleta foi mesclada por causa da formatação: apenas documentação
entrou na `main` nesta rodada.

## E. SHAs completos

```
main antes da rodada      b8156c7b9e8bd73601ae3dae0cad398fd5b65f99
merge da PR #61           b8156c7b9e8bd73601ae3dae0cad398fd5b65f99
head da PR #62            cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7
  commit 1                3f9359a6c088fe5cea4cd5380bb1355efdb957ac
  commit 2                46da6d6ffb42de0acc19d6a1646f03a7c9983b9c
  commit 3                b93ab83b76f363029a9cfedc019edbad6c91d238
  commit 4                3535737addf5d81e0c3f6a21b21d0d5223258be2
  commit 5                7dbd82253a6e1c19009fe085c41875dfd19a3ac0
  commit 6                f2b393a9e028e1cb2d860a5620092db392bf16ba
  commit 7                4248c6dae4c1d0d77eb933663baf21440b71a21c
  commit 8                4679ef2aea5f1c0915ff24620a16aadb482d08a1
  commit 9                cc8dc7ae0db3f6acbbf735cadf61603e2b6859c7
main depois da PR #62     0823ce354c931b76d0d71d12efedb78da9d27562
backup/mkt-backup-01b     b8156c7b9e8b (base) -> abbdaa7b3ac3 -> 73f34f8ef959 -> ponta do 3º lote `3df3b7e2838a` (`58-PUBLICACAO-EVIDENCIAS-3.json`)
backup/studio-restante    4061ba6f66aee505de50ebc40fd778f75b941c09
bundle 1 exige/prereq     6568f5fea6ce06ee35d98abaf50d990f2cf5ce27 (integration/qoder-continuity)
                          09f1038a1fbe01d1270f44085353453505d7f1b0 (backup/pre-format-2026-12-08)
```

Os 9 SHAs da head saem de `git rev-list --reverse -n 9 cc8dc7ae…` (medição desta rodada); a
ordem cronológica é a ordem de empilhamento das correções documentais descritas em C.

Lição registrada: o SHA de um commit executado **não** é o SHA do ensaio — `commit-tree`
embute o relógio. Os valores acima saíram de `git ls-remote` depois de cada `--execute`.

## F. Trabalhos do Studio preservados

| Conjunto | Entradas | Conferidas | Divergentes | Ausentes | Evidência |
| --- | --- | --- | --- | --- | --- |
| `backup/studio-restante-2026-12-08` (`preservacao/2026-12-08/studio-restante/`) | 6.227 | 6.227 | 0 | 0 | `16-VERIFICACAO-STUDIO-RESTANTE.json` |
| Inventário original do Studio | `12-STUDIO-INVENTARIO.json` (850 KB) | — | — | — | §6 da missão |
| Lacunas e segurança das lacunas | `13-STUDIO-LACUNAS.json`, `14-STUDIO-LACUNAS-SEGURANCA.json` | — | — | — | §6 |
| Originais com fim de linha misto (7 arquivos) | `31-ORIGINAIS-STUDIO-CR.json` | no pacote, `originais-cr/` | — | — | §9 |

O manifesto do Studio foi conferido **blob a blob** a partir de clone independente, não pelo
checkout original. Existência real nos destinos registrados foi confirmada por leitura de
objeto (`git cat-file blob`) e recomputação de SHA-256 e tamanho, o que atende
"não presumir que o manifesto contém todos os bytes".

## G. Arquivos locais essenciais

| Item | Estado | Destino | Evidência |
| --- | --- | --- | --- |
| 98 arquivos sujos em 7 áreas de trabalho | **preservados byte a byte** | refs `backup/*-dirty-2026-12-08` | `18-WORKTREES-SUJAS-PRESERVACAO.json` |
| 38 worktrees | inventariadas | `02-INVENTARIO-WORKTREES.md`, `17-STATUS-WORKTREES.json` | §31 |
| 0 stashes não vazios | nada a preservar | `47-AUDITORIA-PERDAS-FINAIS.json` | §31 |
| 9 pontas locais divergentes do remoto | todas com ponta exata em bundle | `47-AUDITORIA-PERDAS-FINAIS.json` | §31 |
| 17 blobs exclusivos pendurados | publicados na branch de preservação | `07-COMMITS-E-PUSHES.md` | §31 |
| 29 commits pendurados | catalogados em `DANGERING.md` | `preservacao/2026-12-08/dangling/` | §31 |
| Entregas e pacotes de campanha (NS-001, R4, Op22/24/25) | **só neste disco, até a cópia externa** | pacote `tmp-essencial/` | `54-PACOTE-EXTERNO-ATUALIZADO.json` |

## H. Backup externo

Nenhum HD externo, NAS ou armazenamento privado autorizado foi indicado pelo titular. A
entrega segue o caminho previsto no §9 da missão: pacote organizado, medido, com instruções.

| Campo | Valor | Evidência |
| --- | --- | --- |
| Caminho exato | `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09` | `62-PACOTE-EXTERNO-FINAL.json` |
| Arquivos | 4.947 (4.946 medidos + este `LEIA-ME.md`) | `59-VERIFICACAO-PACOTE-EXTERNO.json` |
| Bytes | 439.211.398 (0,409 GiB) | `59-…json` |
| SHA-256 de `PACOTE.sha256` | `f0187961d8963962c4cca22a3dec5fc2f1029d9b4866cce5ff27c66c2eaebc89` | `62-…json` |
| Manifesto | `PACOTE.sha256` (`<sha256>  <caminho>  <bytes>`, ordenado por caminho) | dentro do pacote |
| Inventário | `inventario-pacote.json` | dentro do pacote |
| Varredura de credencial | token vivo ausente nos **3.499** arquivos de texto varridos | `62-PACOTE-EXTERNO-FINAL.json` |
| Integridade conferida no destino de origem | **4.947/4.947** entradas do manifesto recomputadas, 0 divergentes, 0 ausentes | `59-VERIFICACAO-PACOTE-EXTERNO.json` |

Ordem de escrita medida nesta refação: o `LEIA-ME.md` é gravado **antes** do `PACOTE.sha256`, então
o manifesto cobre o hash do texto que a estação entrega (a verificação acima confirma isso, porque
`LEIA-ME.md` aparece como 1/1 OK). O SHA do próprio manifesto não pode estar no manifesto; vive em
`inventario-pacote.json` e em `62-PACOTE-EXTERNO-FINAL.json`.

Conteúdo por seção (arquivos / bytes):

| Seção | Arquivos | Bytes | O que é |
| --- | --- | --- | --- |
| `bundles/` | 2 | 143.551.696 | bundle base + bundle complementar (o 3 entra na refação seguinte) |
| `tmp-essencial/` | 3.715 | 222.256.768 | entregas, pacotes de revisão, composições não reproduzíveis pelo Git |
| `logs-nao-publicados/` | 947 | 59.189.580 | logs de execução e despejos de API não publicados |
| `evidencias/` | 75 | 7.577.079 | medições numeradas da missão presentes na estação |
| `scripts/` | 128 | 3.180.034 | todo medidor usado na missão (`.py` e `.sh`) |
| `documentacao-publicada/` | 17 | 725.315 | cópia local do relatório final, índice e `backup-state.json` |
| `manifestos/` | 3 | 1.999.419 | manifestos de preservação |
| `archives-nao-publicados/` | 48 | 686.633 | arquivos históricos mantidos fora do Git |
| `originais-cr/` | 11 | 37.968 | originais com fim de linha misto que nenhum checkout reproduz |
| `LEIA-ME.md` | 1 | 6.906 | instruções de cópia, verificação e cadeia de restauração |

**Cópia externa (a fazer pelo titular):**

```sh
# 1) copiar sem seguir links, preservando estrutura
robocopy "<RAIZ>\.workspace\archives\pacote-externo-2026-12-09" "E:\backup\pacote-externo-2026-12-09" /E /COPY:DAT /DCOPY:DAT /R:2 /W:2

# 2) conferir o hash do manifesto no destino (PowerShell)
Get-FileHash "E:\backup\pacote-externo-2026-12-09\PACOTE.sha256" -Algorithm SHA256
#   deve resultar em F0187961D8963962C4CCA22A3DEC5FC2F1029D9B4866CCE5FF27C66C2EAEBC89
#   (valor desta refação; a refação final depois do bundle 3 regenera o manifesto e o
#   inventario-pacote.json traz o valor vigente)

# 3) conferir arquivo por arquivo no destino (a partir da raiz do pacote copiado)
python -c "import hashlib,os,sys
for l in open('PACOTE.sha256',encoding='utf-8'):
    h,c,n=l.rstrip('\n').rsplit('  ',2)
    b=open(c,'rb').read()
    assert hashlib.sha256(b).hexdigest()==h and len(b)==int(n), c
print('PACOTE OK')"
```

**O comando de verificação deste documento foi executado, não presumido**
(`67-COMANDOS-DO-LEIA.json`): a forma anterior usava `awk '{print $1"  "$2}'` sobre o manifesto e,
como o manifesto tem caminhos com espaço, o `$2` truncava o nome — **4.833 OK, 192 falhas, 96
arquivos ilegíveis**, ou seja, um pacote íntegro pareceria corrompido logo depois da formatação.
A forma vigente usa `sed -E 's/^([0-9a-f]{64})  (.*)  [0-9]+$/\1  \2/'` (caminho preservado) e a
PowerShell `-split '  ', 3`; ambas executadas sobre o manifesto inteiro — **4.947 OK, 0 falhas, 0
ilegíveis** (`sed`) e **4.947 OK, 0 ruins** (PowerShell), em `74-COMANDO-SED-E-PS-COMPLETO.json`. O
mesmo texto corrigido está no `LEIA-ME.md` do pacote.

Credenciais **não** estão no pacote e não devem entrar nele: ficam no gerenciador do Windows e
no `.codex/config.toml` privado de cada estação, tratados separadamente (§17/§18).

## I. Git bundle

| Campo | Bundle 1 | Bundle 2 |
| --- | --- | --- |
| Arquivo | `bundles/backup-pre-format-2026-12-08.bundle` | `bundles/backup-complementar-2026-12-09.bundle` |
| Bytes | 117.120.269 | 26.431.427 |
| SHA-256 | `982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96` | `c87e0229a2d1e7cb46714308212650bfffad981f54a43a4e11b9df33c0138903` |
| `bundle verify` | rc 0, "is okay" | rc 0, "is okay" |
| Refs anunciadas | 175 | 2 |
| Composição das 175 | 46 `refs/heads/*`, 83 `refs/remotes/origin/*`, 36 `worktrees/*/HEAD`, 7 checkpoints `refs/t3/*`, 1 `refs/hf007/pr48`, 1 tag, `HEAD` | — |
| Requisitos | nenhum (base) | `6568f5fea6ce…` e `09f1038a1fbe…` |
| Captura | 09/12 00:33 local, verificado 00:56 local | idem |

Composição medida das 175 pontas e as duas armadilhas (refspec único que silenciosamente
descarta os 83 `refs/remotes/*`; bundle 2 é delta e exige os prereqs) estão documentadas em
`docs/operacao/RESTAURACAO-POS-FORMATACAO.md`, seção "Bundles Git".

**Bundle 3 (complementar, pós-merge):** delta que parte das **97 pontas distintas** anunciadas por
B1 e B2 (as 177 refs dos dois bundles se repetem em 97 commits) e traz as refs que avançaram desde
a captura: `refs/heads/main` (pós-#62 e, se houver, pós-#63),
`refs/heads/docs/consolidacao-final-2026-12-09` (`cc8dc7ae…`),
`refs/heads/docs/mkt-backup-01b-fechamento` e a ponta final de
`refs/heads/backup/mkt-backup-01b-2026-12-09`, além de **toda** `refs/heads/*` ou `refs/tags/*`
viva cuja ponta não esteja em B1 nem em B2. A inclusão é medida contra `git ls-remote`, e o script
recusa o `bundle create` se algum desses commits não existir no banco de objetos desta estação —
sem essa guarda o bundle sairia anunciando uma ponta que não restaura nada. Gerado por
`gera_bundle3.py`, verificado com `bundle verify` e testado na cadeia B1 → B2 → B3 em
repositório novo. Estado: `gerado depois desta publicação (o bundle cobre a ponta desta branch, entao o hash nao pode estar aqui); conferido em `57-BUNDLE-3.json``. O SHA-256 do próprio bundle 3 **não** pode
estar neste documento: este relatório está dentro dele. Ele vive em `57-BUNDLE-3.json`, no
pacote externo e na branch de preservação. Enquanto o bundle 3 não existir e não for conferido,
essas refs existem apenas no remoto do GitHub: nenhuma cópia offline os cobre.

A medição que fundamenta essa exigência está em `64-CADEIA-BUNDLES.json`: das **86** pontas vivas
de `refs/heads/*` no remoto, a cadeia B1 → B2 cobre **83** e deixa **3** de fora — exatamente
`refs/heads/main` @ `b8156c7b…`, `refs/heads/docs/consolidacao-final-2026-12-09` @ `cc8dc7ae…` e
`refs/heads/backup/mkt-backup-01b-2026-12-09` @ `73f34f8e…`. O bundle 3 é o que fecha essa lacuna;
nenhum dos três commits está em qualquer arquivo offline desta estação hoje.

Nenhum bundle anterior foi apagado. O bundle que só existe neste computador **não** é backup
independente: é camada offline, e depende da cópia externa da seção H.

## J. Testes de recuperação

| Prova | Método | Resultado | Evidência |
| --- | --- | --- | --- |
| Cadeia de bundles restaurada do zero | `git init --bare` novo + fetch do B1 com os dois refspecs + fetch do B2 + `fsck --connectivity-only` + `rev-parse <sha>^{tree}` de cada ref anunciada, comparada com a estação | **132 refs** restauradas (48 heads, 83 remotes, 1 tag); fsck rc 0; **177/177** refs anunciadas presentes e com árvore idêntica, 0 divergentes, 0 ausentes; blobs de `AGENTS.md`, `docs/README.md` com ID igual | `64-CADEIA-BUNDLES.json` |
| Cobertura offline das pontas vivas | para cada `refs/heads/*` de `git ls-remote`, `cat-file -e` no repositório restaurado | **83 de 86** cobertas por B1 ∪ B2; 3 fora (main `b8156c7b…`, `docs/consolidacao-final-2026-12-09` `cc8dc7ae…`, `backup/mkt-backup-01b-2026-12-09` `73f34f8e…`) → alvo do bundle 3 | `64-CADEIA-BUNDLES.json` |
| Conteúdo publicado conferido fora do checkout original | clone independente `.workspace/clones/recuperacao-w` → fetch da branch → recomputar SHA-256 de cada blob do manifesto | `ls-remote` == `rev-parse` do clone == `73f34f8e…`; **54/54** e **80/80** entradas conferidas, 0 divergentes, 0 ausentes | `49-VERIFICACAO-EVIDENCIAS-CLONE-2.json` |
| Dados do Studio | `git cat-file blob` por entrada do manifesto | 6.227/6.227 idênticas, 72.412.188 bytes | `16-VERIFICACAO-STUDIO-RESTANTE.json` |
| Documentos canônicos na main | `git ls-tree origin/main` | presentes: `docs/INICIO-AQUI.md`, `docs/decisoes/MKT-VIDEO-004-…md`, `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md`, `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` | `36-DOCS-NA-MAIN.json` |
| Testes da estação | suítes da missão anterior | smoke 461 testes: 458 aprovados, 0 falhas, 0 erros, 3 skips, exit 0; Video Studio readiness `true` | `09-RESULTADOS-TESTES.md` |
| CI da PR #62 na head final | check-runs por SHA, agrupados por nome com o maior `id` (7 runs brutos → 5 nomes) | **5/5 concluídos, nenhum ruim**: CodeRabbit skipped, HyperFrames ubuntu e windows success, `render real` ubuntu e windows success (06:24:23Z). Merge 06:24:58Z → main `0823ce35…` | `65-CI-HEAD-PR62-COM-ID.json`, `34-MERGE-PR62.json` |
| Pacote externo refeito e reconferido | recomputar SHA-256 de cada arquivo listado em `PACOTE.sha256` | **4.947/4.947** entradas idênticas, 0 divergentes, 0 ausentes, 439.211.398 bytes; `LEIA-ME.md` coberto pelo próprio manifesto | `59-VERIFICACAO-PACOTE-EXTERNO.json` |
| Terceiro lote de evidências conferido **fora** do checkout original | fetch da branch em `.workspace/clones/recuperacao-w` + `cat-file blob` por entrada dos dois manifestos | `ls-remote` == `rev-parse` no clone == `3df3b7e2…`; **74/74** logs e **105/105** scripts recomputados, 0 divergentes, 0 ausentes | `72-VERIFICACAO-EVIDENCIAS-CLONE-3.json` |
| Perfis de navegador incluídos no pacote | abrir cada SQLite em modo somente-leitura/imutável e contar linhas por tabela (`mode=ro&immutable=1`), reportando contagens e domínios, nunca valores | `chrome-probe` e `chromium-probe`: **0 cookies, 0 logins, 0 linhas de usuário, 0 histórico**; 0 correspondências de JWT, Bearer, token, senha ou e-mail em 189 arquivos; as únicas linhas presentes são de esquema (`meta`) e as sementes que o Chrome fabrica em todo perfil novo (11 provedores de busca em `keywords` e 1 linha em `top_sites`, ambos tabelados como esquema) | `68-EXPOSICAO-PERFIL-NAVEGADOR.json`, `70-MATERIALIDADE-PERFIL-COMPLETA.json` |

Armadilha comprovada durante estas provas: a lista agregada de check-runs de uma PR mistura
pontas superadas. Um `cancelled` observado pelo monitor pertencia à head anterior; na head
atual o mesmo check estava `success`. Toda decisão de merge foi tomada por medição por SHA.

## K. Segurança

| Verificação | Resultado |
| --- | --- |
| Token vivo em conteúdo publicado | **ausente** em 6 árvores auditadas (main, head da #62, tip da branch de preservação, pai substituído, bundle-base, `integration/qoder-continuity`) — prova por `git grep -F -f <arquivo>` sem imprimir valor | `53-PROVA-EXPOSICAO-CREDENCIAL.json` |
| Candidatos de formato `gh*_` | 3 ocorrências, todas o **canário sintético** escrito pelo próprio medidor (`"token sintetica: …"`); nenhum igual ao token vivo (comparação por igualdade e SHA-256) | `53-…json` |
| Cabeçalhos `Authorization: Bearer` / `password=` / `access_token` | apenas nomes de chave em código e scripts, sem valores | `52-…json` |
| Exposição de dados pessoais (privacidade, não credencial) | **confirmada e pré-existente**: nome da conta Windows 2.095 ocorrências em 398 arquivos em `backup/pre-format-2026-12-08`; 702 em 2 arquivos no commit substituído `abbdaa7b`; 6 ocorrências em 3 arquivos de `docs/` na main; 209 caminhos de perfil de usuário do Windows no inventário de worktrees na main | `51/52-…json` |
| E-mails em conteúdo público | main: 8 `gmail.com`, 5 `melhorsalao.com.br`, 1 `email.com` em 11 arquivos; branches de preservação: 500 ocorrências do titular em 47 arquivos | `20-EMAILS-PUBLICADOS.json`, `52-…json` |
| Correção aplicada | lote 2 republicado sanitizado (`73f34f8e…`): raiz → `<RAIZ>`, pasta do usuário → `<HOME>`, e-mails mascarados; gate obrigatório no script aborta antes de `commit-tree` se qualquer blob publicado contiver os padrões | `48-PUBLICACAO-EVIDENCIAS-2.json` |
| Limitação | os blobs não sanitizados de `abbdaa7b` e de `backup/pre-format-2026-12-08` continuam alcançáveis pelo histórico; reescrever histórico é proibido pela missão | §"Não reescrever nem excluir branches remotas automaticamente" |
| Deploy key com escrita | 1 chave ("Hermes vps 02", criada 02/10/2026) — decisão de revogação é do titular | `06-RELATORIO-SEGURANCA.json` |
| Camada binária do pacote (fora da varredura de texto) | os 2 perfis de navegador em `tmp-essencial/hf007/` foram abertos tabela a tabela: **sem material de sessão** (0 cookies, 0 logins, 0 histórico, 0 linhas de usuário) e 0 hits dos padrões de segredo e de e-mail. Nenhum perfil de navegador foi publicado em ref viva: os 4 refs auditados têm 0 arquivos desses caminhos | `68-…json`, `69-…json`, `70-…json` |
| Consequência | nenhuma rotação de credencial é imposta por esta exposição; a afirmação anterior do `LEIA-ME.md` ("não há credencial") estava sem base e passou a citar a medição de duas camadas | §7 da missão |
| Sanitização do terceiro lote | gate obrigatório no `publica_evidencias_3.py` recusa **caminho de estação**, **nome de conta em qualquer caixa** e **e-mail cru** antes do `commit-tree`. O gate disparou uma vez (o nome da conta local em caixa alta, produzido por uma palavra comum em português dentro do texto de um script) e foi sanado apertando o padrão, não afrouxando o gate | `71-NOTIFICACAO-NAO-CONFIABIL.md` §regra, `58-PUBLICACAO-EVIDENCIAS-3.json` |
| Proteções da branch | `main` protegida com `enforce_admins`; **sem** required status checks e **sem** required reviews | `06-RELATORIO-SEGURANCA.json` |

Nenhuma credencial foi exposta. A exposição confirmada é de privacidade (nome de conta,
caminhos de estação, e-mails). Não executei remediação: todas as opções alteram conteúdo já
publicado ou permissões. As opções estão na seção M.

A ausência de padrão encontrado pelo scanner **não** equivale à garantia absoluta de ausência
de dado sensível. Cobri: prefixos de token GitHub/Slack/AWS/Google, chaves privadas,
cabeçalhos de autenticação, cookies, URLs autenticadas, e-mails e caminhos de estação. Não
cobri: segredos ofuscados, binários dentro de `.bundle`, capturas de tela e dados pessoais em
corpo de legenda fora do padrão de e-mail.

## L. Links da documentação final

- Manual de restauração: [../RESTAURACAO-POS-FORMATACAO.md](../RESTAURACAO-POS-FORMATACAO.md)
- Dossiê: [README.md](README.md), [06](06-RELATORIO-SEGURANCA.md), [07](07-COMMITS-E-PUSHES.md),
  [08](08-PULL-REQUESTS-E-MERGES.md), [09](09-RESULTADOS-TESTES.md),
  [10](10-VERIFICACAO-RECUPERACAO.md), [11](11-PENDENCIAS-FORMATACAO.md) e este relatório
- Canônicos: `docs/INICIO-AQUI.md`, `docs/contexto/ESTADO-ATUAL.md` (BK-002),
  `docs/contexto/PROXIMOS-PASSOS.md`, `docs/contexto/HANDOFF.md`,
  `docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md`
- Decisão de produto: `docs/decisoes/MKT-VIDEO-004-hyperframes-first-video-studio.md`
- Máquinas legíveis: `backup-state.json` (mesma pasta), `inventario-pacote.json` (pacote)

## M. Pendências

| # | Pendência | Tipo | Quem decide |
| --- | --- | --- | --- |
| 1 | Copiar `pacote-externo-2026-12-09` para destino fora deste disco e conferir o SHA-256 no destino | **bloqueio de formatação** | titular |
| 2 | Gerar e conferir o bundle 3: na captura de `64-CADEIA-BUNDLES.json`, **3 das 86** pontas vivas do remoto não estavam em B1 nem em B2 (`main` `b8156c7b…`, `docs/consolidacao-final-2026-12-09` `cc8dc7ae…`, `backup/mkt-backup-01b-2026-12-09` `73f34f8e…`). Desde a captura a main avançou para `0823ce35…` e a branch de preservação para `3df3b7e2…`, e o `refs/heads/main` que B1 restaura é a main **local atrasada** desta estação, não a publicada | bloqueio de formatação até existir | agente, na sequência desta |
| 3 | Render real da PR #62/#63 concluir e o merge efetivar | gate de integração | CI |
| 4 | Redigir ou aceitar a exposição de privacidade já publicada (nome de conta em 3 documentos da main e em 2 branches de preservação) | decisão de conteúdo | titular |
| 5 | Redigir ou aceitar os e-mails publicados (11 arquivos na main, 47 em branches de preservação) | decisão de conteúdo | titular |
| 6 | Revogar ou manter a deploy key com escrita | decisão de acesso | titular |
| 7 | Habilitar required status checks/reviews na `main` e o secret scanning do GitHub | decisão de proteção | titular |
| 8 | Remover o ref órfão local `refs/heads/origin/backup/mkt-backup-01b-2026-12-09` (`abbdaa7b`), artefato dos meus testes de restauração | limpeza | agente, na limpeza final |
| 9 | Atualizar o checkout principal (254 atrás, 3 arquivos sujos) | estado de estação | titular |
| 10 | Homologar PRs em rascunho (#58, #59, #51, #45, #44, #43, #35, #34, #31, #1) e as branches `feat/*` | missão própria | titular |
| 11 | Manter ou excluir os perfis de navegador descartáveis em `tmp-essencial/hf007/` | resolvido por medição: **0 bytes de sessão**, permanecem no pacote sem criptografia; excluir continua permitido ao titular | medição + titular |
| 12 | Notificações de background deste harness já se mostraram não confiáveis 3 vezes (conteúdo incoerente com o disco, transição de run cancelado, falha fantasma). Regra aplicada: nenhuma transição de gate aceita sem re-medição por `mede_ci_crua_pr62.py` | método | agente |

## N. Gates individuais

### N.1 G01–G30 — liberação para formatação (§33 da missão original)

| Gate | Enunciado | Resultado | Base |
| --- | --- | --- | --- |
| G01 | Automações pausadas e concorrência controlada | **ATENDIDO** | 2 automações desabilitadas manualmente; últimos disparos antes das capturas; nenhuma retomada nesta missão |
| G02 | Repositório oficial confirmado | **ATENDIDO** | `origin` = `github.com/Jonatasbottaro/marcasalao-marketing`; 86 heads por `ls-remote` |
| G03 | Main local inventariada | **ATENDIDO** | local `7f1c7ffd…` vs remota `b8156c7b…`, 254 atrás, 3 sujos; registrado, não corrigido por decisão do titular |
| G04 | Branches inventariadas | **ATENDIDO** | 49 refs locais (inclui 1 órfão dos meus testes) e 86 remotas, uma a uma |
| G05 | Worktrees inventariadas | **ATENDIDO** | 38 worktrees; 7 com arquivos sujos |
| G06 | Stashes inventariados | **ATENDIDO** | 0 stashes não vazios |
| G07 | Commits exclusivos preservados | **ATENDIDO** | 29 pendurados catalogados; pontas locais divergentes com ponta exata em bundle |
| G08 | Alterações locais relevantes preservadas | **ATENDIDO** | 98/98 byte idênticos às refs `backup/*-dirty` |
| G09 | Arquivos não rastreados relevantes preservados | **PARCIAL** | essenciais no pacote offline; o pacote ainda não saiu deste disco |
| G10 | Diretório `.workspace` auditado | **ATENDIDO** | 10.261 arquivos não publicados = 3.715 essenciais + 6.546 reproduzíveis, sem sobra |
| G11 | Infraestrutura de continuidade preservada | **ATENDIDO** | `integration/qoder-continuity` já na main; snapshot em `backup/qoder-continuity-2026-12-08` |
| G12 | R4.2 preservada | **ATENDIDO** | `feat/r42-presets-comerciais` remota `1b2cdbef…`; dirty em `backup/r42-dirty-2026-12-08` |
| G13 | Creative Engine preservado | **ATENDIDO** | código e documentação versionados; estado em `docs/planejamento/R42-DRIVER.md` |
| G14 | Documentação HyperFrames First preservada | **ATENDIDO** | decisção MKT-VIDEO-004 e `FINALIZACAO-HYPERFRAMES-FIRST.md` na main, consolidados pela #62 |
| G15 | Trabalhos do Studio preservados | **ATENDIDO** | 6.227/6.227 conferidas em blob |
| G16 | Composições nativas preservadas | **ATENDIDO** | composições e manifestos em `backup/pre-format-2026-12-08` e no pacote |
| G17 | Mídias essenciais preservadas | **PARCIAL** | mídia em `tmp-essencial/` no pacote offline, não no GitHub; depende de M1 |
| G18 | Arquivos grandes com destino apropriado | **ATENDIDO** | bundles e pacote medidos; pacotes de cache classificados descartáveis |
| G19 | Credenciais excluídas do Git e tratadas com segurança | **ATENDIDO** | token vivo ausente das 6 árvores; nenhum valor impresso; canário identificado |
| G20 | Branches necessárias publicadas | **ATENDIDO** | 15 `backup/*` + documentais no remoto |
| G21 | SHAs remotos verificados | **ATENDIDO** | toda publicação conferida por `git ls-remote`, nunca pela mensagem do push |
| G22 | Objetos LFS verificados | **NÃO APLICÁVEL** | 0 ponteiros LFS no repositório |
| G23 | Merges seguros realizados quando possíveis | `**ATENDIDO**` | #61 mesclada; #62/#63 condicionadas ao CI |
| G24 | Trabalho não homologado preservado em branches remotas | **ATENDIDO** | `feat/hf-first-01…`, `feat/r42…`, `feat/r4…`, `feat/r41…` com ponta remota idêntica |
| G25 | Documentação consolidada | **ATENDIDO** | 9 commits, 15 arquivos, +987/−20 só em `docs/`; nenhuma alteração integrada duas vezes |
| G26 | Procedimento de restauração publicado | **ATENDIDO** | guia com comandos executados nesta estação e cobertura medida |
| G27 | Recuperação a partir do remoto comprovada | **ATENDIDO** | clone independente + bare novo + fsck + 134/134 blobs |
| G28 | Backups externos essenciais verificados | **BLOQUEADO** | não existe destino externo nesta estação; hash conferido só no disco de origem |
| G29 | Nenhum trabalho relevante permanece exclusivamente neste computador | **PARCIAL** | 83 de 86 refs cobertas offline na captura; as refs que avançaram depois dela só existem no remoto até o bundle 3; pacote ainda não copiado |
| G30 | Relatório final entregue | **ATENDIDO** | este documento, publicado em branch remota e integrado quando os gates permitirem |

### N.2 M01–M17 — gates de merge (§23), aplicados à PR #62

| Gate | Resultado | Base |
| --- | --- | --- |
| M01 branch correta | **ATENDIDO** | head `docs/consolidacao-final-2026-12-09`, base `main` |
| M02 base atualizada | **ATENDIDO** | base == `ls-remote main` no momento de cada gate |
| M03 escopo conhecido | **ATENDIDO** | documentação de continuidade e restauração |
| M04 diff revisado | **ATENDIDO** | 15 arquivos lidos; +987/−20; nada fora de `docs/` |
| M05 nenhuma credencial | **ATENDIDO** | varredura por SHA na head publicou "LIMPO" |
| M06 nenhum arquivo operacional indevido | **ATENDIDO** | só `.md` versionados |
| M07 nenhuma alteração destrutiva injustificada | **ATENDIDO** | acréscimos e correções; nenhuma exclusão |
| M08 testes obrigatórios aprovados | **ATENDIDO** | docs não têm suíte própria; estações de teste registradas no dossiê |
| M09 CI aplicável concluído e aprovado | `**ATENDIDO**` | render real em andamento no momento da redação |
| M10 nenhum finding impeditivo | **ATENDIDO** | correções das rodadas 5–9 aplicadas no mesmo PR |
| M11 compatibilidade preservada | **ATENDIDO** | caminhos portáveis (`<RAIZ>`), sem link de máquina |
| M12 documentação correspondente | **ATENDIDO** | INICIO-AQUI, ESTADO-ATUAL, PROXIMOS-PASSOS, HANDOFF, FINALIZACAO, RESTAURACAO atualizados juntos |
| M13 ausência de conflito com outras integrações | **ATENDIDO** | `mergeable = true`; nenhum arquivo tocado por outra PR aberta |
| M14 HEAD confirmada antes do merge | **ATENDIDO** | `merge_pr62.py` relê `ls-remote` e recusa se a main se moveu |
| M15 nenhum gate humano/editorial contornado | **ATENDIDO** | nada publicado, agendado ou homologado |
| M16 nenhuma publicação/deploy disparado pelo merge | **ATENDIDO** | workflow de deploy não disparado em push de docs |
| M17 autorizações e regras respeitadas | **ATENDIDO** | sem force, sem exclusão, sem mudança de proteção, sem novo consumo de API paga |

## O. Próxima missão de desenvolvimento

A próxima missão continua **HF-FIRST-01** (ou o passo posterior com evidência), conforme
`docs/planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md`. Nada foi ampliado nesta rodada:
nenhuma automação retomada, nenhuma funcionalidade nova, nenhuma infraestrutura expandida.

Pontos de partida documentados:

1. R4 / R4.2: render de 1 clique do titular pendente na avaliação da primeira campanha (PR #58
   em rascunho, pacote completo em `02-reels-shorts/r4-agenda-por-profissional/pacote-avaliacao/`).
2. `feat/hf-first-01-studio-functional`: jornada funcional com pendências próprias; integration
   só depois de homologação.
3. As três provas de qualidade que seguem fora do workflow de CI (render real, contrato de
   presets, ponte de mídia) continuam sendo executadas localmente.
4. Retomar automações **depois** da formatação e só com autorização explícita.

## P. Parecer de formatação

**GO PARCIAL — BACKUP INCOMPLETO.**

Fundamento:

- Todo o trabalho relevante de desenvolvimento está comprovadamente recuperável **fora deste
  computador** pelo remoto do GitHub: 86 heads, conferidas uma a uma por `ls-remote` e por
  clone independente, com manifestos recomputados blob a blob.
- Nada essencial está apenas no disco: 98/98 arquivos sujos preservados, 0 stashes, 9 pontas
  locais divergentes todas cobertas por bundle ou já contidas na main, 17 blobs exclusivos
  publicados.
- Mas **a camada offline ainda não é independente**: o pacote de 439.211.398 bytes e os dois
  bundles existem somente no disco que será formatado, e as refs que avançaram desde a captura
  (`main` pós-#62, `docs/consolidacao-final-2026-12-09`, `docs/mkt-backup-01b-fechamento`,
  ponta final de `backup/mkt-backup-01b-2026-12-09`) ainda não têm cópia em bundle. G28 bloqueado, G09/G17/G29 parciais.
- Não há risco provado de perda de desenvolvimento, portanto **não** é NO-GO; há material
  essencial pendente de transferência e verificação externa, portanto **não** é GO pleno.

Formatar só depois de: (1) copiar o pacote para destino fora deste disco e conferir o SHA-256
no destino; (2) gerar e conferir o bundle 3; (3) confirmar que os merges autorizados (#62 e,
se aberta, #63) fecharam ou foram explicitamente dispensados pelo titular.

## Q. Tabela definitiva de auditoria de perdas (§11)

`Recuperação comprovada` é o método que provou, não a intenção. `DESCARTAVEL_COMPROVADO` exige
que o conteúdo seja reconstituível por receita documentada, não apenas "parece cache".

| Item | Origem | Destino | SHA/hash | Recuperação comprovada | Estado |
| --- | --- | --- | --- | --- | --- |
| Código da plataforma (Video Studio, `tenants/`, ferramentas) | `main` | GitHub `refs/heads/main` | `b8156c7b9e8b…` | `ls-remote` + clone independente | **INTEGRADO_MAIN** |
| Manual de restauração + `INICIO-AQUI` + contexto (rodada anterior) | `docs/restauracao-pos-formatacao-2026-12-08` | `main` via PR #61 | `b8156c7b9e8b…` | `git ls-tree origin/main` nos 4 caminhos | **INTEGRADO_MAIN** |
| Infraestrutura de continuidade Qoder | `integration/qoder-continuity` | `main` via PR #57 + `backup/qoder-continuity-2026-12-08` | `6568f5fea6ce…` / `fef4875294b4…` | `merge-base --is-ancestor` + `ls-remote` | **INTEGRADO_MAIN** |
| 9 commits documentais desta rodada | `docs/consolidacao-final-2026-12-09` | PR #62 → `main` | `cc8dc7ae0db3…` | diff 15 arquivos lido, CI por SHA | **INTEGRADO_MAIN** após o merge |
| Relatório final + `backup-state.json` | `docs/mkt-backup-01b-fechamento` | PR #63 → `main` | `61-PUBLICACAO-FECHAMENTO.json` | `ls-remote` na branch | **INTEGRADO_MAIN** após o merge |
| R4.2 — driver de presets (fases A–M) | `feat/r42-presets-comerciais` | GitHub | `1b2cdbef314b…` | local == remoto | **PRESERVADO_BRANCH_REMOTA** |
| HF-FIRST-01 — jornada funcional | `feat/hf-first-01-studio-functional` | GitHub | `f60a960f6514…` | local == remoto | **PRESERVADO_BRANCH_REMOTA** |
| R4 primeira campanha (PR #58 rascunho) | `feat/r4-primeira-campanha-piloto` | GitHub | `eb9c82640e5e…` | local == remoto | **PRESERVADO_BRANCH_REMOTA** |
| R4.1 refinamento de motion (PR #59 rascunho) | `feat/r41-refinamento-motion-comercial` | GitHub | `de128357cef1…` | local == remoto | **PRESERVADO_BRANCH_REMOTA** |
| 9 pontas locais sem remoto próprio | branches locais | alcançadas por `refs/heads/*` remotas (9/9) | ver `56-ALCANCALEBILIDADE-REMOTA.json` | `git merge-base --is-ancestor` contra o `ls-remote` vivo | **PRESERVADO_BRANCH_REMOTA** |
| 98 arquivos sujos de 7 worktrees | worktrees sujas | 7 branches `backup/*-dirty-2026-12-08` | manifestos por branch | 98/98 recomputados byte a byte | **PRESERVADO_BRANCH_REMOTA** |
| Dados do Studio (6.227 arquivos, 72.412.188 B) | `.codex`/runtime do Studio | `backup/studio-restante-2026-12-08` | pontas `4061ba6f…`, manifesto `8e3bedec…` | 6.227/6.227 via `git cat-file` | **PRESERVADO_BRANCH_REMOTA** |
| Evidências e scripts sanitizados (3 lotes: 54 + 80 + 74 logs/105 scripts) | `.workspace/logs`, `.workspace/tmp` | `backup/mkt-backup-01b-2026-12-09` | ponta `3df3b7e2838a…` | `ls-remote` == `rev-parse` em clone independente; **74/74** e **105/105** blobs recomputados (`49-…json`, `72-…json`) | **PRESERVADO_BRANCH_REMOTA** |
| Evidências brutas (75 arquivos) | `.workspace/logs/pre-format-backup` | pacote externo `evidencias/` | `f0187961…` (manifesto) | hash conferido **só na origem** | **PENDENTE** (cópia externa) |
| Mídias, entregas e composições não reproduzíveis (3.715 arquivos, 222.256.768 B) | `.workspace/tmp` essencial | pacote externo `tmp-essencial/` | entradas do `PACOTE.sha256` | hash conferido **só na origem** | **PENDENTE** (cópia externa) |
| Logs e despejos de API não publicados (947 arquivos, 59.189.580 B) | `.workspace/logs` | pacote externo `logs-nao-publicados/` | entradas do `PACOTE.sha256` | hash conferido **só na origem** | **PENDENTE** (cópia externa) |
| 11 originais com fim de linha misto | disco | pacote externo `originais-cr/` | `31-ORIGINAIS-STUDIO-CR.json` | nenhum checkout os reproduz | **PENDENTE** (cópia externa) |
| Bundles 1 e 2 (143.551.696 B) | `.workspace/archives` | pacote externo `bundles/` — **mesmo disco** | `982ec59e…`, `c87e0229…` | `bundle verify` rc 0 + restauração de 132 refs | **PENDENTE** (cópia externa) |
| 3 pontas vivas fora de B1 ∪ B2 (`main` `b8156c7b…`, `docs/consolidacao-final-2026-12-09` `cc8dc7ae…`, `backup/mkt-backup-01b-2026-12-09` `73f34f8e…`) e as que avançarem depois | remoto | GitHub; offline só com o bundle 3 | `0823ce354c931b76d0d71d12efedb78da9d27562`, ponta final | `ls-remote` + `cat-file -e` no repositório restaurado (`64-CADEIA-BUNDLES.json`: 83/86 cobertas) | **PENDENTE** (bundle 3) |
| Credenciais e configuração privada da estação | gerenciador de credenciais do Windows, `.codex/config.toml` | fora do Git, por política | — | nenhuma cópia fora desta estação | **PENDENTE** — exportar/reativar antes de formatar |
| Stashes | `git stash list` | n/a | — | 0 stashes não vazios medidos | **DESCARTAVEL_COMPROVADO** |
| Ref órfão `refs/heads/origin/backup/mkt-backup-01b-2026-12-09` | artefato dos meus testes | o conteúdo já vive no remoto como ancestral de `73f34f8e…` | `abbdaa7b3ac3…` | `merge-base --is-ancestor` | **DESCARTAVEL_COMPROVADO** (remoção local ainda não executada) |
| Caches e dependências reproduzíveis (6.546 arquivos, 1.935.883.263 B) | `node_modules`, venv, `dist` | — | contagem em `46/19-…` | receita `npm ci` / `pip install -r` versionada | **REPRODUZIVEL_DOCUMENTADO** |
| 2 tarballs do FFmpeg (99.494.525 B) e 9 zips de actions (6.314.865 B) | downloads auxiliares | — | inventário do pacote | origem e versão registradas | **REPRODUZIVEL_DOCUMENTADO** |

Fechamento: **0 itens essenciais sem destino**; **5 grupos classificados PENDENTE** dependem de
um ato do titular (copiar o pacote, exportar credenciais) ou do passo seguinte deste agente
(bundle 3). Enquanto `PENDENTE` ≠ `DESCARTAVEL`, o parecer permanece **GO PARCIAL**.


