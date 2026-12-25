# R4.2 — Proposta de governança para mudanças de presets

Registro da auditoria AUD-01.3 / MS-INTEGRITY-1004 (22/12/2026). A proposta não cria
ferramenta, registry ou allowlist paralelos: usa o que já existe no repositório e exige
decisão explícita do titular sempre que o conteúdo de um preset mudar. O objetivo é que
nenhuma alteração de conteúdo, versão, hash, registro, allowlist, histórico, expectativa
independente ou teste ocorra por inércia, tolerância automática ou edição local não
registrada.

## 1. Princípios

1. **Decisão explícita antes de assimilação.** Mudança de conteúdo não vira procedência
   porque um teste foi atualizado ou porque o hash novo foi copiado para o registro.
2. **Allowlist é autoridade; registro é descritivo.** `tenants/<tenant>/guardrails.json`
   (`hyperframes.nativeProjectScope` e `hyperframes.nativeProjectSha256Allowlist`) decide
   o que pode renderizar. `platform/registry/preset-templates.json` descreve a identidade
   do template, mas não autoriza por si só.
3. **Identidade é `contentSha256`; `rawSha256` é diagnóstico local.** A projeção de
   conteúdo normaliza CRLF→LF apenas nos arquivos de texto definidos pelo contrato. Só o
   hash de conteúdo confronta a allowlist. `rawSha256` diverge quando o checkout não tem
   pin de linha e nunca substitui a identidade estável.
4. **Nada é aprovado por aproximação.** Não há tolerância genérica, normalização ampla de
   whitespace, hash curinga, "allowlist automática" ou remoção de controle de hash.
5. **Histórico não autoriza o presente.** Hash antigo mantido na allowlist tem veredito
   próprio (`historical-compat`) e continua visível na auditoria; presença na allowlist não
   transforma conteúdo atual em autorizado. Registro vigente nunca aponta para hash
   histórico.
6. **Integridade técnica não é aprovação audiovisual ou comercial.** Um preset pode passar
   em todos os gates de integridade e continuar experimental, sem aprovação editorial,
   visual ou de publicação.

## 2. Ferramentas existentes e papéis

| Fonte | Papel | Ferramenta de verificação |
| --- | --- | --- |
| `presets/<id>/<versão>.json` | Contrato versionado da preset: id, versão, cenas, campos, mídias, perfis, motor. | `npm run content:validate-preset -- --preset <caminho> [--instance <caminho>]` |
| `renderers/hyperframes/compositions/marca-salao/<preset>/` | Projeto nativo efetivamente hasheado. | `platform/src/preset-integrity.ts` (`hashNativeProjectDirectory`, `verifyPresetInstanceManifest`) |
| `.gitattributes` | Pins de EOL que tornam `contentSha256` reproduzível em Windows e Linux. | Revisão do diff e reprodução em checkout limpo (ex.: `git checkout-index` com `core.autocrlf=false`) |
| `platform/registry/preset-templates.json` | Registro descritivo de identidade: `contentSha256`, `rawSha256`, contagem de arquivos, `registeredIn`, `evidence`. | `preset-catalog-cli` / `npm run content:presets -- [--preset <id>] --json` |
| `tenants/marca-salao/guardrails.json` | Autoridade de autorização do projeto nativo do tenant. | `tools/tests/test_tenant_contracts.py` e testes de integridade |
| `platform/src/preset-catalog.ts` e CLI | Projeção única de inventário, `templateSha256`, derivação local, autorização e limitações. | `npm run content:presets -- --json` e testes de catálogo/CLI |
| `platform/tests/preset-audit-expectations.ts` | Expectativas independentes do inventário instalado e da allowlist auditada; não é derivado em runtime de produção. | Testes de integridade, catálogo e processo CLI |
| `tools/tests/test_tenant_contracts.py` | Snapshot independente da allowlist e contrato do tenant no lado Python. | `python -B -m unittest tools.tests.test_tenant_contracts -v` |
| `platform/tests/preset-integrity.test.ts`, `preset-catalog.test.ts`, `preset-catalog-cli-process.test.ts` | Contratos positivos, negativos, portabilidade e processo CLI. | `node --test` sobre os testes compilados |
| `tools/tests/test_render_hyperframes.py` | Comportamento do wrapper, incluindo propagação explícita de `--skip-check`. | `python -B tools/tests/test_render_hyperframes.py -v` |

Nenhuma etapa abaixo exige script novo. Se um comando existente não cobrir uma evidência,
a evidência deve ser produzida por inspeção versionada (diff, árvore limpa, saída JSON do
CLI) e registrada na decisão, não por um mecanismo paralelo de hash.

## 3. Gatilhos obrigatórios de decisão

A decisão explícita do titular é obrigatória quando houver mudança em qualquer um destes
pontos:

- arquivo do projeto nativo de um preset instalado;
- definição da preset (`presets/<id>/<versão>.json`) ou criação de nova versão/id;
- `.gitattributes` que altere a projeção de linha de arquivos do projeto;
- `platform/registry/preset-templates.json`;
- `hyperframes.nativeProjectSha256Allowlist` ou `hyperframes.nativeProjectScope`;
- `platform/tests/preset-audit-expectations.ts` ou snapshot Python da allowlist;
- regras que alterem como hash, registro ou autorização são conferidos;
- inclusão, remoção ou reclassificação de hash histórico ou órfão.

Mudanças exclusivamente documentais que não descrevam conteúdo/hash vigente seguem o
fluxo documental normal, sem relaxar nenhum gate acima.

## 4. Fluxo obrigatório

### Etapa 1 — Abrir a decisão com o diagnóstico

Registrar em `docs/decisoes/` (formato decisão do projeto) antes de integrar a mudança,
contendo no mínimo:

- motivo, escopo e tenant;
- tipo da mudança: conteúdo semântico, formatação/EOL, nova versão, manutenção de
  registro/allowlist ou remoção de hash histórico;
- arquivos atingidos e diff (`git diff` e, quando aplicável,
  `git diff --ignore-space-at-eol --exit-code`);
- hashes antigos e novos (`contentSha256` e `rawSha256`) com a árvore/commit de origem;
- prova de que a mudança é legítima e compatível com o escopo autorizado da preset;
- decisão de versão: mudança semântica exige nova versão da preset; reconciliação
  estritamente de formatação/EOL no mesmo arquivo só é admitida quando provada sem mudança
  semântica, sem arquivo novo/removido e com decisão explícita;
- decisão sobre histórico: hash anterior permanece na allowlist como `historical-compat`
  salvo decisão expressa do titular;
- expectativas independentes e testes que serão atualizados/adicionados;
- veredito separado: integridade técnica e aprovação visual/comercial.

Sem essa decisão registrada, a mudança fica bloqueada e não deve ser integrada.

### Etapa 2 — Alterar conteúdo ou definição na versão correta

1. Preservar o princípio de que conteúdo publicado não é reescrito silenciosamente. Se a
   mudança alterar sentido, texto, mídia, estrutura, timing ou qualquer arquivo do projeto
   nativo, criar nova versão de preset (ou novo id, conforme o contrato) em vez de substituir
   a identidade da versão anterior.
2. Se a mudança for exclusivamente de formatação/EOL e houver decisão registrada, aplicar a
   correção mínima, sem alterar arquivos/estrutura, e demonstrar a equivalência semântica.
3. Não adicionar arquivo fora do escopo da preset, mídia estranha, dependência nova ou
   alteração em campanhas reais.

### Etapa 3 — Fixar e reproduzir o hash com os meios existentes

1. Fixar os pins de linha necessários em `.gitattributes` (texto em LF; vendor JS conforme
   o contrato de cada preset) antes de considerar o hash estável entre estações.
2. Calcular o padrão oficial com `hashNativeProjectDirectory` (via testes ou projeção do
   catálogo) e conferir a reprodução em árvore limpa sem CRLF implícito — por exemplo,
   `git checkout-index` para diretório temporário sob `<RAIZ>/.workspace/tmp/<tarefa>` com
   `core.autocrlf=false`, e leitura da árvore atual.
3. Confirmar que `contentSha256` é idêntico nas duas leituras e que `rawSha256` só difere
   quando o checkout local não tem pin. Não gravar hash obtido apenas da árvore de trabalho
   sem essa conferência.
4. Confirmar que o workspace temporário existe apenas sob `<RAIZ>/.workspace/` e remover o
   que for descartável ao final.

### Etapa 4 — Atualizar registro e allowlist com decisão explícita

1. Atualizar `platform/registry/preset-templates.json` com o novo `contentSha256`,
   `rawSha256` (quando aplicável), contagem de arquivos e evidência, mantendo o registro
   coerente com a definição e a versão.
2. Atualizar `tenants/marca-salao/guardrails.json`: acrescentar o novo hash **somente**
   após a decisão registrada; manter o hash anterior como histórico compatível salvo
   decisão expressa em contrário; nunca alterar `nativeProjectScope` por conveniência.
3. Se houver hash órfão sem dependência comprovada, classificá-lo como
   `HISTORICO_SEM_DEPENDENCIA_COMPROVADA` e mantê-lo com veredito
   `blocked-orphan-retain`. Remoção só ocorre com autorização expressa do titular e
   evidência de que nenhuma dependência legítima atual ou histórica o utiliza.
4. Não editar testes para "aceitar" o hash novo antes de registro e allowlist estarem
   decididos; o teste deve falhar enquanto a decisão não existir.

### Etapa 5 — Atualizar expectativas independentes e testes

Atualizar em conjunto, na mesma decisão:

- `platform/tests/preset-audit-expectations.ts`: inventário, hashes de conteúdo/raw,
  contagem de arquivos, estado de integridade e snapshot exato da allowlist com origem e
  veredito;
- `tools/tests/test_tenant_contracts.py`: snapshot Python correspondente;
- `platform/tests/preset-integrity.test.ts`: cobertura positiva do preset reconciliado,
  detecção de hash histórico, preservação de negativos com fixtures deliberadamente
  alterados;
- `platform/tests/preset-catalog.test.ts` e `preset-catalog-cli-process.test.ts`: quando o
  inventário ou a projeção do catálogo mudar, manter a igualdade com os arquivos reais.

Cobertura permanente mínima que não pode ser removida:

- original, V2 e V2 Compact positivos após a reconciliação legítima;
- portabilidade Windows/Linux fixada por `.gitattributes`;
- arquivo adulterado sem atualização do registro é recusado;
- registro atualizado sem autorização da allowlist é recusado;
- hash errado, preset ausente do registro e entrada inesperada são recusados;
- projetos antigos sem pin de linha continuam aceitos pela projeção de conteúdo;
- hash histórico é detectável e não autoriza o conteúdo atual;
- recusa de conteúdo não autorizado permanece coberta;
- testes negativos existentes com fixtures alterados continuam presentes;
- falha corrigida não mantém teste de falha esperada: o caso Compact corrigido deixa de
  ser `BLOCKED` e passa a positivo, mantendo o histórico e os negativos.

### Etapa 6 — Verificar sem relaxar gates

Executar, na `<RAIZ>` indicada pela estação, os comandos aplicáveis sem render local:

```bash
cd "<RAIZ>/platform"
npm run build
npm run typecheck
npm run content:validate-preset -- --preset "../presets/<id>/<versao>.json"
npm run content:presets -- --preset <id> --json
node --test --test-reporter=spec dist/tests/preset-integrity.test.js \
  dist/tests/preset-catalog.test.js dist/tests/preset-catalog-cli-process.test.js
cd "<RAIZ>"
python -B -m unittest tools.tests.test_tenant_contracts -v
python -B tools/tests/test_render_hyperframes.py -v
git diff --check
```

A verificação completa da plataforma (suíte TS, contratos e CI nos sistemas suportados)
é condição para o veredito técnico. Render local ou publicação não fazem parte desta
decisão de integridade e exigem autorização própria.

## 5. Modelo de decisão

```markdown
# MKT-PRESET-XXX — <título>

Data: <dd/mm/aaaa>
Escopo: <preset id>@<versão> / tenant <tenant>
Tipo: <conteúdo semântico | formatação/EOL | nova versão | registro/allowlist | histórico>

## Diagnóstico
- Motivo e evidência do diff:
- Arquivos alterados (contagem, novos/removidos):
- Prova de equivalência semântica (se formatação/EOL):

## Identidade
- Versão da preset: <manter | nova versão/id>
- origin/commit ou árvore de origem:
- contentSha256 anterior:
- contentSha256 novo:
- rawSha256 novo (e prova de pin):
- reprodução em checkout limpo (Windows/Linux):

## Decisões (explícitas do titular)
- [ ] Versão/conteúdo aprovados
- [ ] Registro descritivo atualizado
- [ ] Allowlist do tenant atualizada
- [ ] Hash anterior mantido como historical-compat (ou decisão de remoção)
- [ ] Hash órfão mantido como blocked-orphan-retain (ou decisão de remoção)
- [ ] Expectativas independentes (TS e Python) atualizadas
- [ ] Testes positivos/negativos/portabilidade atualizados

## Verificação
- Comandos executados e resultados:
- CI na SHA exata:
- Limitações e pendências:
- Veredito de integridade técnica: <GO | NO-GO>
- Aprovação audiovisual/comercial: <separado, quando houver>
```

## 6. Regras específicas de histórico e allowlist

- A allowlist pode conter hashes históricos para compatibilidade; a auditoria deve
  classificar cada um (`approved-current`, `historical-compat`, `blocked-orphan-retain`)
  e o teste de igualdade exata deve reproduzir essa lista.
- Inclusão de hash novo e atualização do registro são atos distintos: registro sem allowlist
  resulta em `PRESET_INTEGRITY_TEMPLATE_NOT_ALLOWLISTED`; arquivo alterado sem registro
  resulta em `PRESET_INTEGRITY_TEMPLATE_NOT_REGISTERED`.
- Remoção de hash histórico ou órfão é mudança de política, não faxina técnica. Exige
  decisão explícita do titular e varredura de dependências em presets, campanhas,
  manifestos, fixtures, testes e documentação vigente, sem apagar histórico/evidências.
- O hash `c7c020a063b2f24200b814ba3b5909f0930bbc0f98e0e827cef6b07bd606b60a` permanece
  retido como `blocked-orphan-retain` até decisão do titular. Nenhum hash fora da allowlist
  é autorizado por analogia, inclusive `c1efc9a4e426…`.
- A allowlist não é ampliada para "resolver" falha de render. Render que falha por
  integridade deve ser corrigido na causa (conteúdo/registro/decisão), não por novo hash
  automático.

## 7. Limites de `--skip-check` (não substitui a governança de presets)

`tools/render_hyperframes.py --skip-check` é opt-in explícito, padrão desligado e não possui
fallback automático. No HyperFrames (`0.9.103` e `0.10.70`), `hyperframes check` reúne lint
(HTML, timeline, mídia/recursos), runtime, layout, movimento, amostragem automatizada de
contraste (`contrast.samples`, heurística que não substitui auditoria manual completa de
acessibilidade WCAG AA), craft, áudio e HDR; portanto `--skip-check` não é um bypass apenas
de conectividade, ele remove toda essa bateria de verificação. Desde `HF-FIRST-06F.5`
(24/12/2026) e no HyperFrames `0.10.70`, os presets `pc-saas-product-showcase-v2` e
`pc-saas-product-showcase-v2-compact` passam integralmente em `hyperframes check --json`
**sem** `--skip-check` (`0` erros). Mesmo quando usado, continuam obrigatórios os guardrails do tenant, a
conferência do hash nativo contra a allowlist, a guarda de rede (salvo quando check e render
são pulados juntos), a verificação de projeto nativo inalterado e as checagens de saída
VIDEO CLEAN/geometria/duração do adaptador. `--skip-check` não altera registro, allowlist,
hash ou expectativas independentes, nunca autoriza conteúdo novo e não equivale a aprovação
visual. Nos logs de F/G (`.workspace/logs/hf-master-03a/`), o check falhou por bloqueio de
rede do Chrome (`accounts.google.com`, `www.google.com`) durante a amostragem, não por um
achado visual; os renders concluíram com `--skip-check`, mas os logs não registram argv e
não comprovam verificação de layout/contraste/movimento. A afirmação de WCAG AA verificada
no check em relatório anterior de F/G carece de suporte para essas execuções e permanece
como pendência documental, sem alterar a aprovação humana pendente.

## 8. Aplicação registrada em AUD-01.3

- **V2 Compact:** o commit `ae44bc21` removeu os 10 espaços finais de uma linha em branco
  dentro de `<style>` em cada um dos quatro arquivos HTML (quatro linhas, 40 bytes no total),
  sem mudança semântica nem arquivo novo/removido; a árvore `ae44bc21^` reproduz o hash
  original `37b3921c9d603fcb4afc1cc1fdc82371355b6f6abfbf3f32c7b64e15a49d6637`, que permanece
  em `historical-compat`. O hash reconciliado reprodutível em árvore limpa
  `d4bf9ad9076eaab8a178c7a1c968a41f5876fb937c7b5a7e4b30b51c73d6f8cd` foi promovido a
  `approved-current`, atualizado no registro e acrescentado à allowlist conforme a decisão
  registrada na auditoria AUD-01.3.
- **Órfão `c7c020a0…`:** classificado como `HISTORICO_SEM_DEPENDENCIA_COMPROVADA`; permanece
  retido, sem remoção, até decisão explícita do titular.
- **Testes:** o caso Compact deixou de ser falha esperada permanente; a suíte cobre os três
  presets verificados, detecta o hash histórico, mantém os negativos deliberados e cobre o
  wrapper `--skip-check` sem executar render real.
