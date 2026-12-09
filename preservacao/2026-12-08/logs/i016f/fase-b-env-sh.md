# Fase B — auditoria do patch temporário do env.sh (I-016F, 05/12/2026)

Estação: `<RAIZ>` = C:/Users/Usuario/Documents/GitHub/marcasalao-marketing.
Worktree de análise: `.workspace/worktrees/i016f` (branch `docs/i016f-fechamento-homologacao`,
base `origin/main` f8f12093). Worktree i015 usada SOMENTE como fonte de leitura/execução
do env.sh com patch (runtime instalado); nenhum arquivo rastreado dela foi alterado.

## Patch auditado

`renderers/hyperframes/config/env.sh` na worktree i015: ` M` não commitado, +25 linhas,
dois blocos `case MINGW*|MSYS*|CYGWIN*` convertendo via `cygpath -w`:
- bloco 1: TEMP, TMP;
- bloco 2: TMPDIR, PUPPETEER_CACHE_DIR, XDG_CACHE_HOME, HYPERFRAMES_FONT_CACHE_DIR,
  HYPERFRAMES_CACHE_DIR.

Diff preservado: `.workspace/logs/i016d2/env-sh-temporario.diff`.
Versão commitada (main f8f12093) extraída para `.workspace/tmp/i016f/env-committed.sh`.

## Testes dirigidos (sem Chrome, sem render)

| Teste | Contexto | Resultado |
| --- | --- | --- |
| T1 | node nativo com TEMP MSYS `/c/...` injetado pelo bash atual | MSYS **converteu** para `C:\...` aospawnar node; ENOENT apenas porque o diretório não existia (não criado) |
| T2 | `bash -c 'source env-committed.sh && node …'` (SEM patch), cwd i015 | TEMP/TMP/TMPDIR = `C:\…\hf001\temp`; caches = `C:/…` (forma Windows válida); `mkdtempSync(os.tmpdir()+…)` **OK** |
| T3 | mesmo com env.sh COM patch (i015 como está) | TEMP/TMP/TMPDIR/caches = `C:\…`; mkdtemp **OK** — resultado funcionalmente idêntico ao T2 |
| T4 | cadeia real `python subprocess → bash → node` com env.sh commitado | TEMP = `C:\…`; mkdtemp **OK** |
| T5 | TEMP MSYS com **espaço** no caminho (`…/with space/temp`) | MSYS converteu corretamente; mkdtemp **OK** |

Comandos e saídas literais estão no transcript da sessão; este arquivo é o registro
consolidado. Nenhum teste lançou Chrome ou produziu mídia.

## Conclusão

O MSYS2/Git Bash converte automaticamente variáveis de ambiente com valor de caminho
POSIX ao spawnar processos nativos (node). No caminho real do adaptador
(`render_hyperframes.run_adapter` → `bash hf-adapter.sh` → `source env.sh` → `exec node`),
o env.sh **commitado** já entrega TEMP/TMP/TMPDIR e caches em forma Windows-nativa
(`C:\…` ou `C:/…`, ambas resolvíveis), inclusive com espaços no caminho e com o parent
python. `mkdtempSync` funciona sem o patch.

**Classificação: REDUNDANTE no caminho de produção comprovado.** A afirmação do
complemento D2 (§1, "o ajuste é necessário") fica RETIFICADA por esta evidência
controlada: o ENOENT `\c\…` observado na rodada anterior só é reproduzível quando o
node é lançado SEM parent MSYS (contexto de probe/diagnóstico), não na cadeia real.
O patch não explica nem resolve as falhas de Chrome (já estava presente nas tentativas
2–4 falhas e na 5 bem-sucedida — fator diferenciante foi o contexto do servidor).

## Destino recomendado

- **Não versionar o patch** (redundante; o autor marcou "nao versionar").
- **Não remover** o patch da worktree i015 (autorização explícita necessária; missão
  I-016F proíbe descartar).
- Criar teste de regressão que fixa o invariante real: "no Windows, o env.sh commitado
  entrega TEMP em forma nativa ao node e o mkdtemp funciona" — adicionado a
  `tools/tests/test_render_hyperframes.py` (tier fast, contagem de módulos inalterada).
- Nota aditiva no COMPLEMENTO-I-016-D2.md (evidência local) apontando esta retificação.