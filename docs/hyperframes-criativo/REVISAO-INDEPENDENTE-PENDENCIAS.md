# Revisão independente — pendências registradas (HF-004.2)

**Data:** 28/11/2026. **Origem:** revisão somente-leitura do código já publicado na branch
`codex/hyperframes-creative-hf004` (HEAD `296c130aa0d227b18926d332eae6685a6e7fa7f0`), feita
por um segundo agente, por inspeção estática.

**Status global dos três achados (atualizado na HF-005.1, 28/11/2026):** **RIP-01 e RIP-03
reproduzidos/corrigidos com testes; RIP-02 corrigido parcialmente (guarda fail-closed) e
sem prova de execução de navegador nesta estação.** A HF-005.1 confirmou o bloqueio de
navegador (`spawn EPERM` também com Chrome do sistema) e corrigiu um defeito adjacente do
validador de schema (`uniqueItems`); ver §15 do relatório. O relatório canônico é
[HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md). O texto abaixo preserva a
análise original da HF-004.2 como histórico; onde houver divergência, prevalece o relatório
HF-005.

**Status original (HF-004.2):** **NÃO REPRODUZIDOS E NÃO CORRIGIDOS nesta estação.**
Nenhum exploit foi executado, nenhum teste negativo foi escrito e nenhum código foi
alterado. As linhas citadas foram conferidas por leitura do arquivo no commit acima; a
descrição do risco é analítica. Esta página é a fonte canônica dos três itens: backlog,
próximos passos e handoff apenas referenciam este documento, sem copiar o texto.

## Tabela-resumo

| ID | Severidade | Arquivo | Linhas conferidas | Estado |
|---|---|---|---|---|
| RIP-01 | Alta | `renderers/hyperframes/adapter/hf_adapter.mjs` | 90–98 (função), 192/194/204 (chamadas), 313/358–359 (escritas) | CORRIGIDO na HF-005 (reproduzido; 7 testes) |
| RIP-02 | Média | `renderers/hyperframes/adapter/native-project.mjs` | 79–120 | CORRIGIDO E PROVADO na HF-005.2 (guarda fail-closed + proxy de negação; matriz executada no projeto nativo e no gerado) |
| RIP-03 | Baixa | `renderers/hyperframes/adapter/native-project.mjs` | 62–64 (`isRemoteReference`), 66–76 (`validateReference`) | CORRIGIDO na HF-005 (6 testes) |

---

## RIP-01 — `assertInsideRoot()` compara caminhos sem resolver symlinks (ALTA)

| Campo | Conteúdo |
|---|---|
| Identificador | RIP-01 |
| Severidade | Alta |
| Arquivo | [`renderers/hyperframes/adapter/hf_adapter.mjs`](../../renderers/hyperframes/adapter/hf_adapter.mjs) |
| Linhas de referência | 90–98 (`assertInsideRoot`); chamadas em 192 (`workdir`), 194 (`native-project`), 204 (`out`); escritas em 313 e 358–359 (`rmSync`/`copyFileSync`) |
| Descrição | A função resolve `root` e `target` apenas com `path.resolve()` e testa contenção lexicográfica (`startsWith(rootAbs + path.sep)`). `path.resolve()` não segue symlinks, junctions nem mount points: um caminho que permanece "interno" depois de `resolve()` pode fisicamente apontar para fora do projeto. O `root` também não é normalizado por `realpathSync()`. |
| Cenário de risco | Um link simbólico (ou junction no Windows) dentro da árvore do projeto faz `--out`, `--workdir` ou `--native-project` escrito como caminho interno resolver, em disco, fora da raiz. Efeito prático: gravação (`copyFileSync` do MP4/PNG em 358) ou exclusão recursiva de staging (`rmSync` em 313/359) fora do diretório autorizado, violando o regime de portabilidade e contenção do `AGENTS.md`. |
| Evidência | Leitura estática do arquivo no commit `296c130`. Contraste interno já observado no código: `contained()` em [`native-project.mjs:7-14`](../../renderers/hyperframes/adapter/native-project.mjs) usa `realpathSync()` nos dois lados, enquanto `assertInsideRoot()` usa apenas `path.resolve()`. Os dois helpers validam contenção com rigor diferente. |
| Estado de reprodução | **NÃO REPRODUZIDO.** Nenhum symlink foi criado, nenhum comando do adaptador foi executado contra esse cenário nesta estação. |
| Correção proposta (para a próxima IDE) | Validar conteúdo real com `realpathSync()` no ancestral existente mais próximo quando o alvo ainda não existe; normalizar `root` também por `realpathSync()`; rejeitar escapes por symlink/junction/mount; revisar todos os pontos de escrita e remoção (`copyFileSync`, `rmSync`, staging) para que usem o caminho já validado; manter compatibilidade com execução legítima em worktree (`<RAIZ>/.workspace/worktrees/...`) e com o FFmpeg portável; testar em Windows e Ubuntu. |
| Testes exigidos | Negativo: symlink/junction interno apontando para fora → falha `PATH_ESCAPE`; negativo: `--out` com ancestral simbólico fora da raiz; positivo: render/still legítimo em worktree e em checkout principal; positivo: caminho inexistente abaixo da raiz continua aceito; paridade Windows/Ubuntu. |
| Critério de aceite | Nenhum arquivo escrito ou removido fora de `<RAIZ>` em nenhum dos casos; suíte de regressão HyperFrames verde; documentação do adaptador e `GUIA-DO-OPERADOR.md` atualizados com a nova semântica. |
| Dependências | Nenhuma dependência externa. Não exige merge, nem atualização do runtime 0.9.103. |
| Status | **PENDENTE — NÃO REPRODUZIDO NESTA REVISÃO.** |

---

## RIP-02 — Validação estática de dependências externas não cobre JS dinâmico (MÉDIA)

| Campo | Conteúdo |
|---|---|
| Identificador | RIP-02 |
| Severidade | Média |
| Arquivo | [`renderers/hyperframes/adapter/native-project.mjs`](../../renderers/hyperframes/adapter/native-project.mjs) |
| Linhas de referência | 79–120 (`validateLocalReferences`) e 66–76 (`validateReference`) |
| Descrição | A varredura percorre HTML, CSS e JS com expressões regulais fixas (`src`, `href`, `poster`, `data-composition-src`, `srcset`, `url()`, `@import`, `fetch("...")`, `import("...")`, `import "..."`). Uma requisição montada em tempo de execução — template literal com interpolação, concatenação de strings, URL vinda de variável ou de atributo definido por script — não corresponde a nenhum padrão e passa silenciosamente. A validação é **declaratória**, não uma prova de que a página não acessa a rede. |
| Cenário de risco | Um projeto nativo "aprovado" pelo inventário pode, ao carregar no navegador de render, emitir tráfego externo (fonte, imagem, telemetria, endpoint). Consequências: render não determinístico/offline, resultado dependente de serviço externo e quebra da premissa de pacote portátil. Não é elevação de privilégio: o bloqueio efetivo é outro. |
| Evidência | Leitura estática do arquivo no commit `296c130`. O próprio `GUIA-DO-OPERADOR.md` (§4) já declara esta limitação: "A varredura estática de referências não cobre toda construção dinâmica; `PRODUCER_RESTRICT_PAGE_NETWORK=1` é o bloqueio de rede efetivo." |
| Estado de reprodução | **PENDENTE DE VERIFICAÇÃO E TESTES.** Não foi executado um caso com script inline dinâmico; não foi confirmado por log nesta estação que o bloqueio de rede intercepta todos os vetores. |
| Correção proposta (para a próxima IDE) | Documentar explicitamente o limite da varredura estática (defesa em profundidade, não gate); comprovar por teste que `PRODUCER_RESTRICT_PAGE_NETWORK=1` bloqueia `fetch`/`import()`/`XMLHttpRequest`/`WebSocket`/`navigator.sendBeacon`/`<img>`/`<link>` gerados em runtime; considerar auditoria complementar no navegador (contagem de requisições de rede durante o `check`/render) em vez de ampliar apenas regex; não depender só de correspondência textual; preservar composições locais legítimas. |
| Testes exigidos | Negativo: composição com URL remota montada dinamicamente → falha de gate ou bloqueio de rede medido; positivo: composição local com `import()` de arquivo próprio continua válida; medição de requisições de rede no `check` e no render. |
| Critério de aceite | Evidência executável de que nenhuma requisição externa escapa do bloqueio de rede nas variantes testadas, com o limite da varredura estática declarado na documentação. |
| Dependências | Comportamento do `@hyperframes/producer` 0.9.103 (fixado); não atualizar o runtime para investigar. |
| Status | **PENDENTE DE VERIFICAÇÃO E TESTES.** |

---

## RIP-03 — `data:` e `blob:` caem no ramo de caminho local e são rejeitados (BAIXA)

| Campo | Conteúdo |
|---|---|
| Identificador | RIP-03 |
| Severidade | Baixa |
| Arquivo | [`renderers/hyperframes/adapter/native-project.mjs`](../../renderers/hyperframes/adapter/native-project.mjs) |
| Linhas de referência | 62–64 (`isRemoteReference` exclui `data`/`blob`) e 66–76 (`validateReference` segue o ramo de arquivo local) |
| Descrição | `isRemoteReference()` retorna `false` para `data:` e `blob:`, então `validateReference()` trata esses valores como referência de disco: `path.resolve(baseDir, ref)` seguido de `existsSync`/`statSync`. Um recurso embutido legítimo (`data:image/png;base64,...`) não existe como arquivo e é rejeitado com `NATIVE_ASSET_MISSING`. O mesmo vale para `srcset` (linha 91) que também exclui `data`/`blob` antes de chamar a mesma validação. |
| Cenário de risco | Falso positivo: composições válidas e determinísticas que embutem micro-ícones, máscaras ou placeholders em base64 são recusadas pelo inventário nativo. Não há risco de escape nem de rede: o comportamento é restritivo demais, não permissivo demais. |
| Evidência | Leitura estática do arquivo no commit `296c130`. Nenhum projeto da campanha v4 usa `data:`/`blob:` — por isso a falha nunca apareceu nas suítes executadas. |
| Estado de reprodução | **PENDENTE DE CORREÇÃO E TESTES.** Não foi executado caso mínimo com `data:` nesta estação. |
| Correção proposta (para a próxima IDE) | Definir política explícita por protocolo (local, `data:`, `blob:`, remoto proibido), em função nomeada e documentada; validar `data:` por forma permitida (MIME/tamanho máximos) em vez de tratado como caminho; manter proibição efetiva de recursos remotos; manter `blob:` como referência de runtime (não verificável em disco) sem confundir com asset ausente. |
| Testes exigidos | Positivo: PNG/SVG `data:` legítimo aceito; negativo: `http(s):`/`//host` continua `NATIVE_REMOTE_DEPENDENCY`; negativo: `data:` de MIME proibido ou acima do limite recusado; caso `blob:` documentado e coberto. |
| Critério de aceite | Recursos embutidos legítimos aceitos sem abrir exceção para rede; suíte HyperFrames verde; política de protocolos escrita na documentação do adaptador. |
| Dependências | Nenhuma. Pode ser corrigido junto com RIP-02, pois ambos tocam a mesma função. |
| Status | **PENDENTE DE CORREÇÃO E TESTES.** |

---

## Como tratar estes itens

1. **Não corrigir nada daqui:** esta rodada é documental. Cada achado exige reprodução,
   correção e testes próprios na próxima IDE.
2. **Não classificar como vulnerabilidade comprovada:** são análises estáticas não
   reproduzidas. RIP-01 é o único com cenário de escape material; RIP-02 é um limite já
   declarado de defesa em profundidade; RIP-03 é um falso positivo restritivo.
3. **Referenciar, não duplicar:** [BACKLOG.md](BACKLOG.md) (B17/B18/B19),
   [../contexto/PROXIMOS-PASSOS.md](../contexto/PROXIMOS-PASSOS.md) e
   [../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md](../contexto/CONTINUIDADE-HF004-OUTRA-IDE.md)
   apontam para esta página como fonte única dos detalhes.
4. **Revisão independente não significa revisão de segurança formal:** nenhuma
   varredura automatizada de segurança, pentest ou auditoria externa foi executada.
## Atualização HF-005 — o que mudou

| Achado | Correção aplicada | Teste | Limite |
|---|---|---|---|
| RIP-01 | `paths.mjs` com `realpathSync.native`, ancestral existente mais próximo e comparação por componente; adaptador e `stageAssets` revalidam no uso | 7 casos em `tests/security.test.mjs` | — |
| RIP-02 | guarda fail-closed no adaptador + proxy local de negação + preload no `puppeteer-core`; sem a guarda, `check`/`snapshot`/`render` abortam com `NETWORK_GUARD_MISSING`/`NETWORK_GUARD_DISABLED` | `tests/network-guard.test.mjs` (3) e matriz de execução nativa/gerada | loopback e serviços locais seguem alcançáveis por desenho; CLI direto não instala a guarda |
| RIP-03 | classificação explícita de `data:`/`blob:`/`file:`/protocolos e contexto executável | 6 casos | — |

Detalhes, reprodução antes/depois e risco residual: [HF-005-RELATORIO-HARDENING.md](HF-005-RELATORIO-HARDENING.md).
