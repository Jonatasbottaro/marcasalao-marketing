# R4.2 Fase H — evidências da execução (T-048)

Execução de 06/12/2026, sessão do driver `6094e1f5-b2b9-42db-9c39-681976b950c9`,
runId `3155d195-4e93-4ced-b297-6f4630ccbc07`, attemptId
`1657bc17-809d-40bb-849e-61edce7a1b5f`. Worktree `.workspace/worktrees/r42`, branch
`feat/r42-presets-comerciais`. A especificação e o registro completo estão no documento
versionado `docs/planejamento/R42-FASE-H.md` (commits `949e9f5` e `3533f6a`, enviados ao
remoto como push antecipado autorizado — sem PR, sem merge).

## O que foi implementado

- `platform/src/preset-variables.ts` — produtor puro de variáveis `{id: valor}` (H.1/H.2/H.4):
  primitivos apenas, chaves fechadas aos ids declarados, teto de texto com erro legível
  (`PRESET_VARIABLES_VALUE_OVERFLOW` + `detail`), recusa de esquemas executáveis
  (`javascript:`, `data:`, `blob:`, `filesystem:`, `file:`, `vbscript:`) e de URL http(s)
  fora da forma canônica (`PRESET_VARIABLES_URL_SCHEME_FORBIDDEN`). Texto com quebras de
  linha, aspas, acentos e unicode atravessa byte a byte.
- `platform/src/preset-media-verify.ts` — verificação física de mídia (H.3): contenção
  física (`realTarget` + `realpathSync.native`) **e** caminhada lexical componente a
  componente com `lstat` (symlink/junction recusado mesmo apontando para dentro);
  arquivo regular; extensão; teto de bytes (`PRESET_MEDIA_MAX_BYTES`: imagem 20 MB,
  vídeo 200 MB); tipo real por magic bytes (PNG/JPEG/WebP; `ftyp` para vídeo); dimensões
  de imagem por cabeçalho dentro de 64–7680 px; vídeo declara
  `MEDIA_VIDEO_DIMENSIONS_NOT_CHECKED`.
- `platform/src/preset-composition-verify.ts` — conferência das declarações do projeto
  nativo (H.5): todo parâmetro declarado com tipo compatível e orçamento
  (`maxLength` da cena ≥ limite do contrato), slot como variável `string` com binding
  `data-var-src`; atributo não interpretável (inclusive corrompido por apóstrofo,
  detectado por contagem de ocorrências) reprova, nunca passa em silêncio.
- `platform/src/preset-contract.ts` — `PRESET_MEDIA_MAX_BYTES` adicionado (fonte única
  do teto). `platform/src/validate-preset.ts` — `isStagingMediaPath` exportado.
- Inventários fechados das fatias anteriores incorporam os três arquivos novos
  (`beat-plan-validation.test.ts`, `composition-validation.test.ts`,
  `project-validation.test.ts`, `contracts/preset-schema.test.ts`), sem afrouxar agulha.

## Correções relevantes durante a fase

- **Segurança**: a primeira versão da caminhada antisymlink percorria o caminho físico
  (pós-`realpath`), onde junction do meio do caminho já resolvido ficava invisível.
  Corrigida para caminhada lexical antes de qualquer leitura de conteúdo.
- **Convenção**: `composition.project` é o próprio valor `--native-project`; a primeira
  tentativa duplicava o prefixo `renderers/hyperframes/compositions/` e foi corrigida
  antes do commit.
- **Política H.4**: o filtro restrito demais ("qualquer esquema parseável precisa ser
  http") recusava prosa legítima tipo `HTML-like:`; ajustado para recusar só esquemas
  executáveis + exigir forma canônica de http(s).

## Gates executados nesta estação

| Gate | Resultado |
|---|---|
| `npm test` (suíte completa da plataforma) | 1086 tests / 1079 pass / **0 fail** / 7 skipped |
| `content:validate-preset` (gate da Fase G) | exit 0, mesmas 5 linhas de aviso de camada |
| Teste de integração com o projeto real | 6 arquivos, 28 variáveis declaradas (23 parâmetros + 5 slots), 5 bindings |

## Status TaskFlow

T-048 marcado como concluído com status verdadeiro: implementação e testes verdes;
entrega do `variables.json` ao motor é da Fase K; sem render; hash/allowlist seguem para
a Fase I. Nenhum validador, guardrail, threshold ou teste enfraquecido.
