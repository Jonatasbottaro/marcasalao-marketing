# Complemento I-016 — diagnóstico do Chrome no HyperFrames (rodada d2, 05/12/2026)

> **Nota aditiva (05/12/2026, missão I-016F, Fase B):** a revisão da §1 abaixo classificou
> o patch do env.sh como "necessário". Essa afirmação foi **retificada** por testes
> dirigidos controlados (T1–T5, sem Chrome): o MSYS2/Git Bash converte automaticamente
> TEMP/TMP/TMPDIR e caches de forma POSIX para Windows ao spawnar o node nativo; o
> env.sh **commitado** (sem o patch) já entrega TEMP em forma nativa e `mkdtempSync`
> funciona na cadeia real python→bash→node, inclusive com espaços no caminho. O patch
> é **redundante no caminho de produção**; o ENOENT `\c\…` só se reproduz quando o node
> é lançado sem parent MSYS (contexto de probe). O patch permanece sem commit na
> worktree i015, como autorizado. Evidência e tabela de classificação:
> `<RAIZ>/.workspace/logs/i016f/fase-b-env-sh.md`; teste de regressão:
> `EnvShNativeTempTest` em `tools/tests/test_render_hyperframes.py` (branch
> `docs/i016f-fechamento-homologacao`). O texto original abaixo é preservado como
> registro da rodada d2.

Continuação controlada autorizada pelo titular em 05/12/2026: investigar a falha de
inicialização do Chrome e executar UMA nova tentativa de render em sessão desktop
interativa, com sandbox habilitado. Nada foi mesclado, publicado, agendado ou enviado
ao remoto; nenhum workflow remoto disparado; nenhuma outra worktree/branch/trabalho
alterado.

## 1. Escopo e preservação

- Estação: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` (`<RAIZ>` desta máquina).
- Trabalho técnico na worktree existente `<RAIZ>/.workspace/worktrees/i015`
  (branch `codex/i015-homologacao-operacional`, HEAD `cdd8663`, PR #53 Draft).
  Checkout principal NÃO alterado (segue 245 atrás de origin/main, com o mesmo
  `tools/render_local.py` sujo pré-existente, intocado).
- Logs das quatro tentativas anteriores preservados em `<RAIZ>/.workspace/logs/i016d2/`
  (cópia de `logs/i016d1/`: job-ids, studio-render*.log) + `export-status-final.json`
  (último status, job `dc5da5a0fa29`) + `checks/` (11 relatórios de check de 05/12
  13:43–14:13) + `crashdumps/` (6 dumps Crashpad dos probes que crasharam).
- Alteração temporária em `renderers/hyperframes/config/env.sh` registrada em
  `env-sh-temporario.diff` (+25 linhas, dois blocos `case MINGW*|MSYS*|CYGWIN*`
  convertendo TEMP/TMP/TMPDIR/PUPPETEER_CACHE_DIR/XDG_CACHE_HOME/HYPERFRAMES_CACHE_DIR/
  HYPERFRAMES_FONT_CACHE_DIR de formato MSYS para Windows via `cygpath -w`).
  **Revisão:** o ajuste é necessário — processos nativos (Chrome/Puppeteer, mkdtemp)
  não resolvem caminhos `/c/...`; sem ele o perfil falha com ENOENT `\c\...`. Escopo
  correto (só shells MSYS, só com cygpath), marcado "nao versionar". Mantido SEM
  commit, conforme autorização. Estava presente nas tentativas 2–4 (aplicado 14:00)
  e na tentativa 5 — portanto necessário, mas não foi o fator diferenciante.

## 2. Evidência das quatro tentativas anteriores (jobs de 05/12 14:04–14:13)

| Tentativa | Job | Resultado |
| --- | --- | --- |
| 1 | `3449ce2f0877` | failed — HF_CHECK_FAILED (adapter exit 4) |
| 2 | `a1c09599adc2` | failed — idem |
| 3 | `1198189ecd13` | failed — idem |
| 4 | `dc5da5a0fa29` | failed — idem |

Erro observável idêntico nos relatórios de check (artifacts/checks/*.json):

```
Protocol error (Target.setDiscoverTargets): Target closed
Chrome exited with code 2147483651 when launched on its own.
```

- `2147483651` = `0x80000003` = STATUS_BREAKPOINT: aborto muito cedo na inicialização.
- Perfis residuais `hf-chrome-probe-*` em `.workspace/tmp/hf001/temp/` continham
  APENAS `Crashpad/` (com .dmp) — o Chrome morreu antes de criar o perfil.
- Sem eventos "Application Error"/WER para chrome.exe no log Application do Windows
  (crash tratado pelo Crashpad, não pelo WER).
- Intermitência na sessão anterior: checks de 13:46 e 13:48 (`9d122451`, `021054a2`)
  passaram com `ok=true, browserSkipped=false` no meio de checks que falhavam
  (13:43, 13:44, 13:47, 13:53, 14:00 e os quatro renders).

## 3. Comparação de contexto (passo 4 do procedimento)

Cadeia real: `video_studio.py` → `render_hyperframes.run_adapter` →
`bash renderers/hyperframes/scripts/hf-adapter.sh` (linha 53: `source config/env.sh`
a CADA execução) → `node adapter/hf_adapter.mjs` → puppeteer-core → Chrome.
Como o env.sh é re-sourced por execução, o ambiente do adaptador é determinístico
e idêntico entre as tentativas; o que varia é o contexto do processo servidor.

Contexto desta rodada (medido): usuário `Usuario`, **sessão Console 1, estado Ativo**
(`quser`), SessionId=1 confirmado para o processo shell. Chrome completo instalado:
`C:/Program Files/Google/Chrome/Application/chrome.exe` **158.0.8127.108**, resolvido
por `HYPERFRAMES_BROWSER_PATH` (bloco já versionado na branch). Sem junction/symlink
no caminho do perfil (`fsutil reparsepoint` negativo).

Reproduções controladas (sandbox ATIVO, sem `--no-sandbox`, logging oficial
`--enable-logging=stderr --v=1`, scripts em `<RAIZ>/.workspace/tmp/i016d2/`):

| Probe | Contexto | Resultado |
| --- | --- | --- |
| probe-A | Chrome completo, args mínimos, perfil novo em hf001/temp, env filtrado por `buildChromeLaunchEnv` | **VIVO após 10 s** (stderr 115 KB, inicialização normal) |
| probe-hf | Reprodução EXATA do `diagnoseChromeStartup`: `puppeteer.defaultArgs({headless:true})` + args do probe GPU, mesmo perfil/temp/env, `--headless=new` | **VIVO após 10 s** (stderr 59 KB; único warning: command line too long for RegisterApplicationRestart, inócuo) |

Ou seja: mesmo binário, mesmos argumentos headless, mesmo env allowlisted, mesmo
local de perfil e TEMP em formato Windows → Chrome inicia e permanece vivo nesta
sessão interativa. O crash não é do binário, dos argumentos, do env.sh, do caminho
do perfil nem do formato do TEMP.

## 4. Tentativa 5 — render único autorizado (PASSOU)

Servidor iniciado nesta sessão desktop interativa normal:
`python tools/video_studio.py --port 8793 --root .` a partir da worktree i015
(log: `logs/i016d2/studio-render-5.log`). POST `/api/export` com Origin
`http://127.0.0.1:8793`, mesmo trabalho `demo-marca-salao`, perfil
`instagram-reels-video`, kind video, captionsMode clean.

- **Job `e9dbea10e478` — completed em ~40 s** (16:15:55→16:16:35 locais), returncode 0.
- Check report `90202ea9-66ca-49d3-a55b-49dc11e216ea`: **ok=true, browserSkipped=false,
  runtime ok=true** — Chrome real executou. Sandbox ativo: nenhum
  `HYPERFRAMES_CHROME_SANDBOX=0` em env.sh/wrapper; default win32 = sandbox ligado;
  fallback `--no-sandbox` do runtime só se aplica a Linux.
- **MP4 validado por ffprobe independente:** h264, 1080×1920, 30/1 fps, yuv420p,
  duração 14.000000 s, **1 stream de vídeo, 0 streams de áudio** (VIDEO CLEAN,
  MKT-VIDEO-002). 437.908 bytes, sha256 `52806609b3870375a577a16c37b18097a40a9b0fb697bd8599149469331a5090`.
- **Narração TXT** entregue (408 bytes, pt-BR, por cena/tempo 0–4/4–10/10–14 s,
  instrução de gravação externa; texto NÃO embutido no vídeo).
- **delivery-manifest.json** com schemaVersion 1, adapter hyperframes **0.9.103**,
  packageId `execution-v1-35152ea5…`, sha256 dos artefatos e ffprobe embutido.
- **Integração Video Studio confirmada:** `/api/works/open` →
  `deliveries.video.index.overallStatus=completed`, `completedCount=1`;
  export-status persistido.
- Entrega em `.workspace/worktrees/i015/.workspace/studio/works/demo-marca-salao/deliveries/video/instagram-reels-video/`.
  É demonstração técnica, NÃO campanha aprovada.
- Servidor encerrado após a validação; porta 8793 livre (só TIME_WAIT).

## 5. Causa comprovada vs. hipóteses abertas

**Comprovado (observado nesta estação):**
1. As quatro falhas anteriores foram aborto do Chrome no startup
   (STATUS_BREAKPOINT, dumps Crashpad pré-perfil), dentro do check do HyperFrames.
2. A configuração (binário Chrome 158.0.8127.108, argumentos headless do runtime,
   env allowlisted, perfil/TEMP sob hf001/temp em formato Windows, sandbox ativo)
   é FUNCIONAL: reproduções exatas ficaram vivas e o render único completou com
   check ok e entregas válidas.
3. O fator diferenciante entre falha e sucesso foi o **contexto de execução do
   processo servidor** (sessão desktop interativa normal vs. contexto da sessão
   anterior que iniciou o servidor via PowerShell). O patch temporário do env.sh
   estava presente nos dois lados — não explica a diferença.

**Hipóteses ainda abertas (mecanismo exato do contexto anterior):**
- Window station/desktop não interativo, Job object com restrições de UI, ou token
  restrito herdado do executor de tarefas do IDE anterior — qualquer um deles pode
  causar aborto precoce do sandbox do Chrome com STATUS_BREAKPOINT. Não comprovável
  post-mortem (processos encerrados; sem eventos WER). A intermitência da sessão
  anterior (2 checks ok entre falhas) é consistente com contextos alternados de
  lançamento, não com erro persistente de configuração.
- Os 6 dumps preservados em `logs/i016d2/crashdumps/` podem identificar o módulo
  faultante com depurador (análise não executada nesta rodada).
- Se o problema recorrer: instrumentar o início do servidor registrando SessionId,
  window station/desktop e job object do processo e do Chrome filho (mecanismo
  oficial, sem credenciais).

## 6. Próxima decisão (do titular)

1. **Regra operacional:** iniciar o servidor Video Studio em sessão desktop
   interativa normal — caminho comprovado nesta rodada. Nenhum ajuste de código
   é necessário para renderizar nesta estação.
2. **Patch temporário do env.sh:** necessário no Windows/MSYS; decidir se será
   versionado com revisão e testes próprios (não feito aqui; segue sem commit).
3. Opcional: análise dos dumps para fechar o mecanismo do contexto anterior.
4. O complemento pode ser versionado em `docs/` da branch da PR #53 se o titular
   quiser registro permanente entre estações (hoje só em `.workspace/logs/i016d2/`).

## 7. Handoff obrigatório

- **Raiz usada:** `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- **Diretórios auxiliares criados:** `.workspace/logs/i016d2/` (evidências),
  `.workspace/tmp/i016d2/` (scripts de probe) — ambos sob `<RAIZ>`; perfis de probe
  em `.workspace/worktrees/i015/.workspace/tmp/hf001/temp/` (sob a raiz).
- **Todos sob a raiz:** sim.
- **Arquivos permanentes adicionados ao Git:** nenhum (relatório local; env.sh
  segue modificado sem commit, como autorizado).
- **Somente em `.workspace/`:** este complemento, logs, dumps, scripts de probe,
  diff do env.sh, entrega do render (no diretório de trabalho do Studio).
- **Worktrees criadas/removidas:** nenhuma (usada a i015 existente, intacta).
- **Ferramentas portáteis baixadas:** nenhuma (ffprobe do `.workspace/tools/ffmpeg`
  já existente).
- **Temporários removidos:** perfis `hf-diag-*` e `chrome_chrome_url_fetcher_*`
  criados pelos probes desta rodada; servidor da tentativa 5 encerrado.
- **git status:** worktree i015 ` M renderers/hyperframes/config/env.sh` (esperado);
  checkout principal inalterado (sujo pré-existente `tools/render_local.py` intocado).
- **Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
  `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.**