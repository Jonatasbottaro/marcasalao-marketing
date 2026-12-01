# HF-005.4 — Desbloqueio final e prontidão de integração

**Data:** 29/11/2026. **Branch:** `codex/hyperframes-hardening-hf005`. **Worktree:**
`<RAIZ>/.workspace/worktrees/hf005`. **Runtime:** HyperFrames 0.9.103. **Natureza:**
execução autônoma autorizada pelo titular, limitada a diagnóstico, correções focadas,
testes, documentação, commits seletivos e push normal. **Sem merge, deploy, publicação,
agendamento, force push ou abertura de PR.**

Este relatório é a fonte canônica da HF-005.4. O relatório geral
[HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md) §18 resume o mesmo
resultado e aponta para cá.

## 1. Resultado executivo

| Item | Resultado |
|---|---|
| B28 — falha real de Chrome/Studio | **CORRIGIDO**: o Windows passa a preferir o Chrome completo instalado, com sandbox, em vez do `chrome-headless-shell` 158 que aborta |
| Ciclo completo do Studio | **PASSOU**: exportação única e o teste que antes falhava concluíram com `status=completed` |
| B27 — guarda de rede | **REVALIDADO**: 5/5 testes; prova real A/B com B recebendo **zero** requisições |
| Regressão Python `--fast` | **PASSOU**: 486 testes, 0 falhas, 0 erros, 0 skips, 486/486 em 398,024 s, exit 0 |
| CI Windows/Ubuntu | **NÃO EXECUTADO / BLOQUEADO**: workflow rascunho só `workflow_dispatch`, ainda ausente da branch padrão; sem `gh`, token ou autorização para PR |
| Cache externo legado | **BLOQUEIO DE ARMAZENAMENTO** declarado; nenhuma escrita nova observada nesta rodada |
| Push normal | **REALIZADO** após os commits desta rodada, sem force; HEAD local = origin |
| Aprovações visual/editorial/comercial | **PENDENTES** — não são decisão técnica |

## 2. Causa raiz comprovada

O Studio falhava em `HF_RENDER_FAILED`, com o adaptador saindo em 5 e o detalhe
`Protocol error (Target.setDiscoverTargets): Target closed`. O Chrome encerrava com
`2147483651` = `0x80000003` (`STATUS_BREAKPOINT`).

O caminho de render do HyperFrames usa o `chrome-headless-shell` baixado no cache. Nesta
estação, o build `158.0.8127.88` aborta no Windows quando o sandbox do Chrome está ativo.
Com a **mesma linha de argumentos**, a matriz de 18 variantes mostrou:

| Variante | Resultado |
|---|---|
| Argumentos exatos do render, sandbox ativo | aborta `2147483651` |
| Demais variantes sem `--no-sandbox` | abortam |
| Mesma linha com `--no-sandbox` | inicia |
| Chrome completo do sistema `158.0.8127.89`, mesmos argumentos, sandbox ativo | inicia e renderiza |

Logs: `.workspace/logs/hf005/hf0054-shell-exact.log` e a matriz em
`.workspace/logs/hf005/shell-matrix/`. O `launchWithChromeSandboxFallback` do runtime só
repete sem sandbox no Linux (`platform === "linux"`), portanto o Windows não tinha
segunda tentativa. O problema **não** era a guarda de rede: o mesmo projeto falhou com e
sem o preload, e o `check` direto passou com exit 0.

## 3. Correção aplicada

Em `renderers/hyperframes/config/env.sh`, quando `HYPERFRAMES_BROWSER_PATH` não está
definido e o sistema é Windows (Git Bash/MSYS/Cygwin), o wrapper procura o Chrome completo
nos caminhos padrão (`%ProgramFiles%`, `%ProgramFiles(x86)%` e `%LOCALAPPDATA%`). Se
encontrar, exporta o caminho em formato misto (`C:/...`) para o Node. Se não encontrar,
emite aviso e mantém o comportamento anterior.

Decisões deliberadas:

- **Não** foi usado `HYPERFRAMES_CHROME_SANDBOX=0`: isso enfraqueceria o sandbox em todas as
  execuções, inclusive no Chrome completo, e não é necessário nesta estação.
- **Não** foi alterado o runtime HyperFrames nem seu `node_modules`; a instrumentação
  temporária `[hf-diag]` usada no diagnóstico foi removida.
- Um valor explícito de `HYPERFRAMES_BROWSER_PATH` sempre tem precedência; a detecção só
  age quando a variável está vazia.
- A guarda de rede e o preload fail-closed não foram alterados por essa correção.

O caminho de detecção é portátil entre estações: usa caminhos relativos à raiz do projeto
para caches e apenas localiza o navegador instalado no sistema. Em Linux/CI a detecção não
é executada.

## 4. Validação do Studio

| Execução | Resultado | Evidência |
|---|---|---|
| Exportação única com Chrome do sistema forçado por ambiente | `status=completed`, exit 0 | `.workspace/logs/hf005/hf0054-single-studio-system.log` |
| Exportação única com detecção automática do `env.sh` | `status=completed`, exit 0 | `.workspace/logs/hf005/hf0054-single-studio-auto.log` |
| Teste que falhava (`test_full_export_restart_reuse_and_failed_reexport`) | `OK`, 1 teste em 150,252 s | `.workspace/logs/hf005/hf0054-studio-fixed.log` |

O teste cobre exportação, reinício, reutilização e reexportação com falha controlada. A
correção não relaxou asserções nem pulou etapas: o mesmo teste era `failed` antes e agora
termina `completed`.

## 5. Revalidação da guarda e das bordas de segurança

Os cinco testes de `network-guard.test.mjs` continuam passando. Foram acrescentadas
asserções para lacunas reais, sem novo teste de fachada:

| Borda | Verificação | Resultado |
|---|---|---|
| Registro legítimo | `page.goto` externo **não** adiciona porta; `page.goto` loopback adiciona só a porta exata | passou |
| Navegação arbitrária | iframe/fetch/WS/beacon para B não autorizam B | B com zero requisições no laboratório real |
| Redirect | A redireciona para B; B continua negado | `bHitCount: 0` |
| Isolamento entre navegadores | `goto` do primeiro não autoriza o segundo | passou |
| Exposição | proxy escuta somente `127.0.0.1` | passou |
| Teardown | fechar um navegador encerra só o próprio proxy | passou |

Prova real: `.workspace/logs/hf005/hf0054-loopback-lab.log`. O laboratório abriu Chromium
real, autorizou A e tentou B por IPv4, `localhost`, `[::1]`, IP de LAN, redirect, fetch,
imagem, CSS, script, import dinâmico, WebSocket, `sendBeacon`, iframe e subcomposição.
Todos os caminhos para B foram bloqueados; `bHitCount` ficou `0`.

**Limites que continuam valendo:** o CLI direto `npx hyperframes` fora do
wrapper/adaptador continua sem guarda e permanece **BLOQUEADO**; a guarda protege o
navegador, não impede que o servidor local da página faça egresso por conta própria; e
loopback na porta autorizada continua acessível por desenho.

## 6. Regressão e estado final

A suíte completa foi executada depois da correção, com FFmpeg portátil, `TEMP`/`TMP`
dentro de `.workspace` e sem `HYPERFRAMES_BROWSER_PATH` manual (para exercitar a detecção
automática). Resultado: **486 testes, 0 falhas, 0 erros, 0 skips**, 486/486 em
398,024 s, exit 0 (`Resultado: APROVADO`).

Log: `.workspace/logs/hf005/hf0054-suite-full.log`.

Os artefatos preservados não foram alterados:

| Artefato | Bytes | SHA-256 |
|---|---:|---|
| `reel-v4-hf0052.mp4` | 5.286.851 | `0f006ef52f5556509f37f404c78ae4cdb1fdd6807707b8b15d76e3e8c0f9b0a6` |
| `hf0052-reel-v4-delivery.zip` | 5.753.733 | `8e11253fbdc44acf122e4e8bea5990e95fc03fa76e144ad8a2222b6e4d89bcd3` |
| Composição nativa `reel-v4` | 23 arquivos | `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3` |

## 7. CI — bloqueio estrutural, não mascarado

O workflow `hyperframes-validation.yml` existe nesta branch, mas é rascunho com gatilho
**somente** `workflow_dispatch`. O GitHub só oferece dispatch manual de um workflow que já
existe na branch padrão. Como esta rodada não autoriza merge, PR ou alteração de gatilho,
não há como executar Windows/Ubuntu a partir desta branch. Também não há `gh`, token ou
senha disponíveis nesta estação.

Portanto: **CI NÃO EXECUTADO**, sem declarar paridade multiplataforma e sem promover o
rascunho para `push`/`pull_request`. A decisão de promover o workflow ou abrir PR continua
do titular.

## 8. Cache e armazenamento

Os caches novos da tarefa ficavam em `.workspace/tmp/hf0054/` (`hyperframes-cache` com
303.829.235 bytes no fechamento) e foram removidos na limpeza final; os logs de evidência
foram preservados. Os caches legados **preexistentes** fora da raiz
continuam:

- `%USERPROFILE%\.cache\hyperframes`: 324.418.224 bytes, 2.068 arquivos.
- `%USERPROFILE%\.cache\puppeteer`: 750.651.223 bytes, 593 arquivos.

O arquivo mais recente do cache HyperFrames externo era de 02:41 de 29/11 e o do
Puppeteer de 05/10/2026; nenhuma escrita nova foi observada após as execuções desta
rodada. Os caches não foram removidos porque são compartilhados e sua remoção exige
autorização específica.
**Isso é um bloqueio de armazenamento declarado**, não uma exceção omitida.

## 9. Git, commits e push

Os quatro commits anteriores foram preservados. Esta rodada acrescenta commits seletivos
para a correção, o teste da guarda e a documentação. O push é normal, sem force; o HEAD
local deve ser conferido com `git log -1` e comparado a
`origin/codex/hyperframes-hardening-hf005`.

| Assunto | Conteúdo |
|---|---|
| Correção | preferência pelo Chrome do sistema no Windows |
| Teste | isolamento, registro, exposição e teardown da guarda |
| Documentação | este relatório, §18, estado, handoff, backlog, plano e evidências |

## 10. Pendências que permanecem

- Aprovação visual, editorial e comercial da versão exata: **PENDENTE**.
- Execução Windows/Ubuntu em GitHub Actions: **BLOQUEADA** pela ausência do workflow na
  branch padrão e pela falta de credencial/PR autorizado.
- B29: caches legados fora da raiz: **BLOQUEADO** para remoção sem autorização.
- CLI direta sem guarda: **BLOQUEADO** como cobertura universal.
- Nenhum merge, deploy, publicação ou agendamento foi feito.
