# Critérios de revisão somente-leitura — Fase K (T-051), integração com o Video Studio

Preparado às 01:59Z de 07/12/2026 pela sessão `6dc80e5d-…` **enquanto o driver horário continua
sendo o executor principal**. Nada foi reivindicado na fila; nada do worktree foi tocado. Este
arquivo é evidência local de estação (`.workspace/`, fora do Git).

## Superfícies reais onde a Fase K toca (levantadas por grep na worktree `r42`, ponta `882eb0d`)

| Superfície | Local | Papel na revisão |
| --- | --- | --- |
| Prontidão do motor por tenant | `tools/video_studio.py:824` (`tenant_hyperframes_ready`), `:2251` (`hyperframes_readiness`) | a seleção de motor tem de **consultar** a camada de integridade, não reimplementá-la |
| Prévia do motor | `tools/video_studio.py:2268` (`hyperframes_preview`) | porta de entrada natural da preset; conferir se a instanciação passa pelo verificador |
| Inventário cru (drift) | `tools/video_studio.py:923`, consumido em `studio_queue.py:439/1176/1278/1302` e `studio_review.py:1198` | **projeção crua = gate de deriva**; não pode virar autoridade de allowlist |
| Badde de entrega com `hyperframes_dir` | `tools/video_studio.py:1675` (`_delivery_badge_summary`) | onde a evidência de origem (preset/instância) precisa aparecer sem inventar status |
| Templates do Studio | `tools/video_studio.py:2342-2358` → `tools/studio_templates.py` (`list_templates`, `get_template`, `save_as_template`, `duplicate_work`, `plan_variations`, `create_variations`) | **não criar segunda arquitetura**: a preset entra como projeção sobre esses fluxos, ou a Fase K declara por que não |
| Substituição por instância | `tools/studio_templates.py:391-396` (`_row_overrides`: `name`, `title`, `hook`, `cta`), aplicadas em `:554-556` | os 23 parâmetros da preset **não** cabem nesse caminho hoje; conferir se a Fase K amplia o conjunto de overrides ou usa outro |

## O que verificar no run da Fase K (evidência antes de parecer)

0. **A pendência que a própria Fase I deixou para K.** `docs/planejamento/R42-FASE-I.md` §9.2 pede
   explicitamente: "conectar `verifyPresetInstanceManifest` ao envio real da fila e ao
   `native_project_inventory` do Python, **eliminando a segunda implementação de digest**". É o
   critério de aceitação natural da Fase K (o §9.1, de coluna única de hash, a Fase J já resolveu).
   Conferir se o run da K fecha isso, ou se declara por que ficou para L/M.

1. **R-1 honrado.** A §12 de `docs/planejamento/R42-FASE-J.md` exige: instanciar → materializar sem
   tocar o template → conferir o hash derivado → confessar na evidência. Se o relatório afirmar
   "parametrização por sub-composição resolvida" sem mostrar o hash resultante, é alegação sem prova.
2. **Autoridade de conteúdo.** A comparação de allowlist na nova camada deve usar **`contentSha256`**
   (decisão do passe `882eb0d`). Se algum código novo em `tools/` chamar `rawSha256` como credencial,
   sinalizar.
3. **Nenhum hash autoadicionado.** `git diff -- tenants/` vazio continua sendo o corte. Acrescentar
   `c1efc9a4…` à allowlist é decisão do titular; a Fase K deve reportar bloqueio, não contorná-lo.
4. **Uma arquitetura só.** A camada `platform/` (TypeScript) é o verificador; o Studio (Python) é o
   consumidor. Se a Fase K reimplementar validação em Python em vez de chamar a camada, é desvio a
   registrar.
4b. **Ponte: reuso ou mecanismo novo?** (pedido explícito do titular em 07/12, 02:15Z — o parecer de
   fechamento **tem** de responder a esta pergunta.) A casa já tem o padrão: `shutil.which('node')` +
   `subprocess.run` em `tools/studio_media.py:341`, `tools/studio_planning.py:991/1042`,
   `tools/render_local.py:250`, `tools/render_pipeline.py:78`, com o pre-voo exigindo `python` +
   `node` + `platformBuild` e `has_bridge` derivado disso (`tools/studio_queue.py:1984`/`:2023`).
   Classificar o run em um dos três casos, com arquivo e linha:
   - **(a) reusou a ponte existente** — chamou a camada pelo caminho já consagrado (novo helper em
     cima de `shutil.which('node')`, ou `validate-preset-cli` / build do `platform/dist` já coberto
     pelo `platformBuild`), sem criar segundo mecanismo de invocação;
   - **(b) estendeu o padrão** — adicionou invocação de Node em arquivo novo, mas seguindo o mesmo
     contrato de resolução (`shutil.which` + confinamento + timeout) e reportando indisponibilidade
     pelo pre-voo; aceitável, declarar como extensão;
   - **(c) mecanismo paralelo** — caminho próprio de Node/validação fora do padrão (ex.: chamar o
     `.mjs` do adaptador diretamente, ou reimplementar o agregado em Python), o que contradiz "não
     criar uma segunda arquitetura paralela de produção".

5. **Limites do contrato.** 1 fase, ≤1 render real, sem merge/deploy/publicação/API paga; fechar os
   processos que o próprio run abriu; trava adquirida por criação exclusiva e liberada com
   `existsSync` registrado (não com intenção).
6. **Gate Python.** `pytest` não existe nesta estação; se o driver também não medir, a lacuna continua
   aberta e precisa aparecer no relatório consolidado (não pode sumir).
7. **Varredura de glifos** nos arquivos escritos (regra de verificação da memória do projeto).

## Estado de referência no momento em que este checklist foi escrito

`RUN.lock` **ABSENT** · worktree limpa em `882eb0d`, em dia com `origin` · ledger: T-041…T-050
`completed`, nenhum `running`, T-051 `pending` · `plan.rootSessionId` = `d9ace776-…` · próximo tick
do cron previsto para ~02:10Z.
