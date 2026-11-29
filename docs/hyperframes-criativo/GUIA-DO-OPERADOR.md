# Guia do Operador — HF-004

**Data:** 28/11/2026. **Objetivo:** operar o Reel v4 e o Video Studio sem confundir
validação técnica, revisão humana e liberação comercial.

## 1. Antes de abrir o Studio

Trabalhe no checkout/worktree autorizado. Resolva a raiz pelo Git e confine os temporários
da tarefa; não use caminho de máquina fixo nem `%TEMP%` global.

```bash
ROOT="$(git rev-parse --show-toplevel)"
export HYPERFRAMES_TASK=hf004
source "$ROOT/renderers/hyperframes/config/env.sh"
export PYTHONDONTWRITEBYTECODE=1
```

O `env.sh` aplica o confinamento completo de `HOME`/`USERPROFILE`, TEMP/TMP/TMPDIR,
npm, Puppeteer, XDG, fontes, rede da página e FFmpeg portátil. Não substitua esse
confinamento apenas por `TEMP`/`TMP`; não altere variáveis globais do sistema.

Verifique pré-requisitos e inicie o painel local:

```bash
python tools/video_studio.py --check --json
python tools/video_studio.py --port 8765
```

O endereço é local. Não exponha a porta para a rede nem trate o Studio como serviço de
aprovação automática.

## 2. Selecionar o projeto nativo

1. Abra/crie o trabalho da Marca Salão no Studio.
2. Selecione HyperFrames explicitamente no controle Motor; não há escolha implícita.
3. Informe `renderers/hyperframes/compositions/marca-salao/reel-v4` como caminho relativo.
4. Salve `work.renderer`; a escolha deve persistir sem fallback silencioso.
5. Confira que o projeto tem `index.html`, 23 arquivos no inventário e um dos
   hashes revisados: `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3`
   (checkout CRLF) ou `cd733af07f33d3ca25749b2cc5ee5a10e691aba99072003147521c0f4d650888` (LF).
6. O hash precisa constar da allowlist técnica `internal-draft` do tenant. Alterar
   qualquer byte exige nova revisão técnica e atualização da allowlist; isso não
   equivale a aprovação visual, editorial ou comercial.

Caminho absoluto, `..`, symlink ou diretório sem `index.html` deve ser recusado. O
`--native-project` do adaptador precisa apontar para o mesmo diretório real de `--workdir`.

## 3. Validar antes de renderizar

Comandos de conferência, sem criar novo render:

```bash
PROJECT="$ROOT/renderers/hyperframes/compositions/marca-salao/reel-v4"
python .agents/skills/motion-quality-reviewer/scripts/check-motion.py \
  --project-dir "$PROJECT" --json
python .agents/skills/brand-visual-compliance/scripts/validate-brand.py \
  --tenant tenants/marca-salao \
  --request 02-reels-shorts/hf-piloto-001-organizacao-agenda/pedido-reel.video-request.json \
  --composition "$PROJECT/index.html" --json
```

Para `check` do HyperFrames, execute o binário local a partir do projeto:

```bash
(
  cd "$PROJECT"
  node "$ROOT/renderers/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs" check
)
```

Os wrappers `hf-project.sh`, `hf.sh` e `hf-adapter.sh` aceitam `HYPERFRAMES_TASK`.
O padrão continua `hf001`; para HF-004, exporte `HYPERFRAMES_TASK=hf004` antes de
executá-los. O nome é validado como um componente simples, sem caminho ou `..`, e
o diretório canônico deve permanecer sob `<RAIZ>/.workspace/tmp/`. Exemplo:

```bash
HYPERFRAMES_TASK=hf004 bash renderers/hyperframes/scripts/hf-project.sh \
  "$PROJECT" check --strict
```

O gate canônico atual já passou em `check --strict`: `check-v4-strict-current.json`
registra `ok=true`, seis arquivos e zero erros. O relatório contém o aviso esperado
`film_silent` e o informativo `audio_none`, compatíveis com VIDEO CLEAN; não se deve
adicionar áudio para removê-los.

## 4. Render autorizado

Somente renderize quando a tarefa autorizar. Exemplo do adaptador nativo:

```bash
HYPERFRAMES_TASK=hf004 bash renderers/hyperframes/scripts/hf-adapter.sh \
  --profile-json <perfil-compilado.json> \
  --root "$ROOT" --tenant marca-salao \
  --workdir "$PROJECT" --native-project "$PROJECT" \
  --out "$ROOT/.workspace/tmp/hf004/output/reel-v4-final.mp4" \
  --quality delivery
```

O adaptador valida marca, plano, hash allowlistado, referências declaradas,
imutabilidade, `check`, render e ffprobe. A varredura estática de referências não
cobre toda construção dinâmica; `PRODUCER_RESTRICT_PAGE_NETWORK=1` é o bloqueio de
rede efetivo. O MP4 deve ter H.264, 1080×1920, 30 fps, 24 s e zero áudio. Não
acrescente faixa silenciosa, música, TTS ou áudio original. Se o projeto mudar
durante o render, espere `NATIVE_PROJECT_MUTATED`.

## 5. Fila, congelamento e divergência

- Ao enfileirar, o Studio congela request, projeto, mídias, renderer e inventário SHA-256.
- O staging copia somente os arquivos do inventário e confere cada hash.
- Alteração de projeto ou mídia após o congelamento deve gerar divergência.
- `retry_item` revalida o snapshot; `use_current=true` cria um novo snapshot. Não use
  “usar atual” para mascarar mudança não revisada.
- HyperFrames força `captionsMode=clean`; não peça SRT para satisfazer teste legado.

## 6. Revisão, versões e entrega

1. Inspecione frames reais e a comparação com HF-003.6.
2. Revise hierarquia, safe zone, crop, transição 16 s, UI financeira e CTA.
3. Registre revisão por versão; `draftFingerprint`, snapshot, origens e renderer ficam
   vinculados. Aprovar peça antiga não libera a versão nova.
4. Gere pacote de revisão interna somente após gates técnicos; liberação comercial
   exige revisão humana registrada para a versão exata.
5. Mantenha narração PT-BR separada; o MP4 não leva legenda narrativa queimada.
6. Registre hash da mídia, hash nativo, linhagem e aprovações visual/editorial/commercial.

## 7. Estado que impede liberação comercial

- Aprovações humanas `false`.
- Validação técnica dos cinco PNGs concluída (`check`, `snapshot`, geometria e inspeção
  do agente); aceite visual humano ainda pendente.
- O canônico técnico é o MP4 reconciliado (`058c8827…f7dff`), escolhido após PSNR
  médio 64,576685 dB, SSIM All 0,999800 e inspeção de dez pares; o anterior
  (`925fd444…3941e`) fica preservado como histórico. Aprovação humana continua pendente.
- E2E nativo do Studio concluído com `ok=true`; interação visual por clique/captura
  permanece pendente por viewport nativo indisponível.
- ZIP final `hyperframes-hf004-1-campaign-v4-final.zip` construído do HEAD commitado
  (`296c130`, árvore limpa) e conferido pelo veredito externo
  `package-hf004-1-final-verification.json` (`ok=true`, 15 checagens, 15/15 itens,
  SHA-256 `8e62383e…a61d`, 12.157.887 bytes, 153 entradas). O ZIP preliminar permanece
  preservado como histórico. **Ambos vivem em `.workspace/` e não vão ao Git.**
- Regressão ampla concluída com 75 testes, 0 falhas, 1 skip e exit code 0
  (`regression-native-08.log`, `OK (skipped=1)`) — **executada no Windows**; a evidência em
  Ubuntu/GitHub Actions ainda não existe.
- B11 resolvido: leitura de subprocesso com `encoding="utf-8", errors="replace"`;
  nenhum `UnicodeDecodeError` no log final.
- Arimo como desvio temporário de Arial.
- Três achados de revisão independente (RIP-01/RIP-02/RIP-03) registrados sem correção em
  [REVISAO-INDEPENDENTE-PENDENCIAS.md](REVISAO-INDEPENDENTE-PENDENCIAS.md); ao operar o
  adaptador, lembrar que `assertInsideRoot()` não resolve symlink (RIP-01) e que a
  varredura estática de referências não cobre JS dinâmico (RIP-02).

Consultar [PLANO-DE-TESTES.md](PLANO-DE-TESTES.md), [EVIDENCIAS.md](EVIDENCIAS.md) e
[HANDOFF.md](HANDOFF.md). Nenhum comando deste guia autoriza publicar ou agendar.
## HF-005 — operação após o hardening (28/11/2026)

- O adaptador agora **falha fechado** sem `PRODUCER_RESTRICT_PAGE_NETWORK` em
  `true|1|yes|on`. O wrapper `config/env.sh` já exporta `1`; ao chamar `node
  hf_adapter.mjs` direto, exporte a variável ou receba `NETWORK_GUARD_DISABLED` (exit 3).
- `workdir`, `native-project` e `out` são conferidos pelo caminho **físico**. Junction ou
  symlink apontando para fora da raiz é recusado com `PATH_ESCAPE` (exit 3), mesmo que o
  caminho textual pareça interno. Não contorne criando link; use caminho real.
- O hash do projeto nativo agora é estável entre checkout LF e CRLF e continua
  `cc36aeab…c9c3` para o Reel v4; se ele divergir, o projeto foi alterado, não o sistema de
  arquivos.
- Se o render falhar com `spawn EPERM` ou o navegador não abrir, o ambiente está
  restringindo processos; registre o bloqueio e rode em estação sem essa restrição. Não
  desligue a checagem de rede para "resolver".
- Para enviar a branch, autentique com Git Credential Manager ou `gh auth login`. Se o Git
  falhar com `SEC_E_NO_CREDENTIALS`, use `git -c http.sslBackend=openssl ...` (não desligue
  `http.sslVerify`). Se o servidor responder 401, a credencial está inválida: reautentique;
  não force push. Diagnóstico completo no relatório §15.2.

Detalhes e risco residual: [HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md).