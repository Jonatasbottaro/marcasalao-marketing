# MISSÃO AUTÔNOMA R4.2
# MARCA SALÃO MARKETING
## IMPLEMENTAÇÃO DE PRESETS COMERCIAIS REUTILIZÁVEIS NO VIDEO STUDIO

**Repositório:** https://github.com/Jonatasbottaro/marcasalao-marketing

**Responsável:** IDE 1 — agente de arquitetura, desenvolvimento, integração, produção audiovisual e qualidade.

**Prioridade:** Alta.

**Modalidade:** execução autônoma de desenvolvimento, implementação modular, integração com o Video Studio, testes funcionais, homologação técnica e documentação.

**Primeiro preset:** SaaS Product Showcase v1.

**Objetivo estratégico:** transformar a capacidade audiovisual comprovada nas missões R4 e R4.1 em uma funcionalidade reutilizável e operacional da fábrica Marca Salão Marketing.

---

# 1. CONTEXTO E MOTIVAÇÃO

O projeto Marca Salão Marketing passou por diversas etapas de desenvolvimento, integração, organização, estabilização e homologação técnica.

As missões anteriores comprovaram:

- Funcionamento do Video Studio.
- Integração com HyperFrames.
- Renderização local.
- Composições nativas.
- Utilização de GSAP.
- Aplicação de motion design.
- Validação de identidade visual.
- Validação de áreas seguras.
- Validação de contraste.
- Controle de proveniência.
- Produção de MP4.
- Política VIDEO CLEAN.
- Narração separada.
- Manifestos e hashes.
- Compatibilidade de CI com Windows e Ubuntu.

A missão R4 produziu a primeira campanha candidata.

A missão R4.1 refinou essa campanha, produzindo o candidato C com uma composição audiovisual significativamente mais elaborada.

Entretanto, a produção do candidato C ainda dependeu de:

- Construção manual da composição HTML.
- Configuração de timelines.
- Preparação de sidecars.
- Criação de projetos nativos.
- Registro de hashes na allowlist.
- Preparação de VideoRequest.
- Utilização de endpoints da API do Studio.
- Intervenções técnicas para criar e recuperar trabalhos.

Esse processo não é adequado como fluxo normal de uma fábrica que pretende produzir campanhas continuamente.

A missão R4.2 deve reduzir essa dependência.

O objetivo não é produzir mais uma versão do vídeo R4.

O objetivo é transformar os padrões criativos e técnicos comprovados no candidato C em um sistema de presets comerciais reutilizáveis.

---

# 2. OBJETIVO PRINCIPAL

Implementar a primeira versão de uma biblioteca de presets comerciais integrada ao Marca Salão Marketing.

O primeiro preset será:

- Nome comercial: **SaaS Product Showcase v1**
- Nome em português: Demonstração Comercial de Produto
- Identificador sugerido: `saas-product-showcase`
- Versão inicial sugerida: `1.0.0`

Adaptar identificadores e nomenclaturas aos contratos existentes do repositório.

O preset deverá permitir reutilizar:

- Estrutura narrativa.
- Composição visual.
- Hierarquia tipográfica.
- Layout.
- Animações.
- Transições.
- Timing.
- Elementos gráficos.
- Destaques da interface.
- Estratégia de CTA.
- Validações.
- Padrões de exportação.

Permitindo substituir:

- Nome da campanha.
- Títulos.
- Subtítulos.
- Textos comerciais.
- Narração.
- Capturas do produto.
- Mídias.
- Informações demonstradas.
- CTA.
- Domínio, dentro das regras autorizadas do tenant.

A troca de conteúdo não deve exigir que o operador edite diretamente:

- HTML.
- JavaScript.
- CSS.
- Timelines GSAP.
- Arquivos internos HyperFrames.
- Sidecars de motion.
- Allowlists.
- Schemas.
- Código-fonte do Studio.

Essa condição é fundamental para considerar o preset efetivamente reutilizável.

---

# 3. ESTADO DE REFERÊNCIA

Consultar o estado atual do repositório e confirmar as seguintes referências históricas.

## 3.1 — Main

Último merge conhecido da frente I-016F:

`6568f5fea6ce06ee35d98abaf50d990f2cf5ce27`

## 3.2 — PR #58

Campanha R4 original.

Branch de referência:

`feat/r4-primeira-campanha-piloto`

HEAD conhecido:

`eb9c82640e5eb04aa97d352129ece625e0ec699b`

## 3.3 — PR #59

Refinamento criativo R4.1.

Branch:

`feat/r41-refinamento-motion-comercial`

HEAD conhecido:

`de12835`

Consultar o SHA completo.

A PR #59 foi criada empilhada sobre a branch da PR #58.

CI informado:

- 4/4 checks aprovados.
- Zero reruns.
- HyperFrames validado em Ubuntu e Windows.
- Render real validado em Ubuntu e Windows.

## 3.4 — Candidato C

Características verificadas:

- HyperFrames 0.9.103.
- 1080 × 1920.
- 9:16.
- 30 FPS.
- 25 segundos.
- 750 frames.
- H.264.
- Zero faixas de áudio.
- 2.118.133 bytes.

SHA-256:

`ae7919b1b6db41c4c87c1e1eaac77fdc49dba8eca93b7c6d28c1c3c9098484e5`

Caminho de referência:

`<RAIZ>/.workspace/entregas/r41/02-candidato-c/candidato-c.mp4`

O candidato C foi analisado pelo titular com auxílio do ChatGPT e selecionado como referência técnica e criativa para desenvolvimento do primeiro preset.

Isso não representa aprovação automática da campanha para publicação comercial.

## 3.5 — Capacidades comprovadas do candidato C

- 144 tweens.
- Seis sidecars de motion.
- 37 asserções.
- Animações utilizando transform e opacity.
- Cinco cenas.
- Identidade visual canônica.
- Recortes de capturas.
- Demonstração de funcionalidades reais.
- Destaques visuais.
- Narração sincronizada por cena.
- Composição nativa HyperFrames.

Não exigir que todos os futuros trabalhos tenham exatamente 144 tweens ou 37 asserções.

Esses números descrevem a implementação de referência, não uma meta universal de qualidade.

---

# 4. AUTORIZAÇÃO E LIMITES DA MISSÃO

O titular autoriza:

- Investigação completa da arquitetura existente.
- Auditoria dos contratos.
- Desenvolvimento de módulos.
- Criação de schemas.
- Desenvolvimento de serviços internos.
- Implementação de registro de presets.
- Parametrização de composições.
- Integração com a API do Studio.
- Implementação de interface necessária para selecionar e utilizar o primeiro preset.
- Correções relacionadas à persistência e reabertura de trabalhos criados pelo preset.
- Desenvolvimento de testes.
- Refatorações pequenas e diretamente justificadas.
- Renderizações reais controladas.
- Documentação.
- Commits temáticos.
- Push normal.
- Criação de PR Draft.

Não está autorizado:

- Merge.
- Deploy.
- Publicação de campanhas.
- Agendamento.
- Contratação de serviços.
- Utilização de APIs pagas.
- Instalações globais.
- Alteração da aplicação Salão02.
- Reescrita completa do Video Studio.
- Substituição do HyperFrames.
- Instalação do Reanimate.
- Alteração da PR #51.
- Exclusão das campanhas anteriores.
- Remoção de branches ou worktrees de outras sessões.
- Alteração de configurações globais de segurança.
- Desativação do sandbox.
- Enfraquecimento de validadores.
- Aceitação indiscriminada de projetos HTML ou JavaScript enviados pelo operador.

A R4.2 autoriza alterações estruturadas necessárias à biblioteca de presets, diferentemente da R4.1, que era principalmente uma missão de produção audiovisual.

Entretanto, manter o desenvolvimento incremental e modular.

Não transformar esta missão em uma reescrita de toda a fábrica.

---

# 5. FASE A — PREFLIGHT E ISOLAMENTO

Antes de qualquer alteração:

1. Identificar a raiz oficial do projeto.
2. Ler `AGENTS.md`.
3. Verificar Git.
4. Verificar branches.
5. Verificar worktrees.
6. Verificar sessões ativas.
7. Verificar PRs.
8. Verificar o estado da main remota.
9. Confirmar HEAD e base das PRs #58 e #59.
10. Confirmar a integridade do candidato C.

Executar, conforme ambiente:

```bash
git rev-parse --show-toplevel
git status --short --branch
git remote -v
git worktree list --porcelain
git fetch origin --prune
git ls-remote origin refs/heads/main
```

A raiz oficial conhecida é:

`C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`

Resolver a raiz oficial a partir do checkout principal, não confundir com o caminho retornado dentro de uma worktree auxiliar.

O checkout principal possui alterações de outras sessões e está desatualizado.

Não executar pull, reset, clean, stash ou troca de branch sobre ele.

## 5.1 — Worktree exclusiva

Nome sugerido:

`<RAIZ>/.workspace/worktrees/r42`

Branch sugerida:

`feat/r42-presets-comerciais`

Como a R4.2 depende da composição e das correções da R4.1, utilizar o HEAD confirmado da PR #59 como base, caso ela ainda não tenha sido integrada.

Nesse cenário, criar uma PR empilhada sobre a branch da #59.

Se as PRs anteriores já estiverem integradas, verificar a ancestralidade e utilizar a main atual quando apropriado.

Não incorporar branches sem compreender a dependência.

Não executar merges entre as frentes automaticamente.

Registrar:

- SHA da base.
- SHA inicial.
- Branch.
- Dependências.
- Worktree.
- Estratégia de integração futura.

## 5.2 — Diretórios auxiliares

Utilizar:

- `.workspace/logs/r42/`
- `.workspace/tmp/r42/`
- `.workspace/entregas/r42/`

Conservar ferramentas, caches e artefatos sob a raiz oficial, conforme `AGENTS.md`.

Não apagar a branch remota duplicada identificada na R4.1 sem autorização específica.

---

# 6. FASE B — RECUPERAÇÃO DO CONTEXTO TÉCNICO

Ler a documentação canônica, especialmente:

- `AGENTS.md`
- `docs/README.md`
- `docs/contexto/README.md`
- `docs/contexto/ARQUITETURA.md`, se existente.
- `docs/contexto/ESTADO-ATUAL.md`
- `docs/contexto/PROXIMOS-PASSOS.md`
- `docs/contexto/HANDOFF.md`
- `docs/governanca/CI-E-PRS.md`
- `docs/governanca/DOCUMENTACAO.md`
- `docs/governanca/MAPA-DOCUMENTAL.md`
- `docs/guia-painel-video-studio.md`
- `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md`
- Decisões MKT-VIDEO-002 e MKT-VIDEO-003.
- Contratos HyperFrames.
- Contratos de VideoRequest.
- Contratos de tenants.
- Guardrails.
- Contratos de mídia.
- Schemas de composição.
- Documentação de motion.
- Documentação de exportação.
- Documentação da fila e dos trabalhos persistentes.

Localizar e ler integralmente os artefatos versionados da R4.1.

Investigar especialmente:

- Projeto nativo do candidato C.
- `index.html`.
- Cinco composições de cena.
- Timelines GSAP.
- Assets derivados.
- Proveniência.
- Sidecars.
- VideoRequest.
- Narração.
- Registro de hashes.
- Alterações em `.gitattributes`.
- Alterações nos testes de contratos de tenants.

Confirmar os caminhos reais por leitura do repositório.

Não inventar nomes de arquivos ou interfaces.

## 6.1 — Pontos de atenção históricos

O relatório final da R4.1 apresentou inconsistência na denominação de F-P1 e F-P2.

Recuperar o significado canônico das pendências no checklist original da R4:

- F-P1: texto "Cliente não identificado".
- F-P2: ícone de sino de notificações.
- F-P3: nome fictício da demonstração.

Não propagar a renomeação incorreta para o sistema de presets.

Verificar também a divergência entre os nomes fictícios mencionados nos relatórios e os assets efetivamente utilizados.

Utilizar a proveniência real como fonte de verdade.

Não modificar retroativamente os materiais históricos.

---

# 7. FASE C — AUDITORIA DA ARQUITETURA ATUAL

Antes de criar novos módulos, investigar o que já existe.

Mapear:

1. Catálogos existentes.
2. Presets existentes.
3. Templates de mídia.
4. Templates de composição.
5. Tenants.
6. Brand-kits.
7. VideoRequests.
8. Projetos nativos.
9. Registro de allowlist.
10. Persistência de trabalhos.
11. Rotas da API.
12. Video Studio.
13. Fila de produção.
14. Adaptador HyperFrames.
15. Adaptador local-pipeline.
16. Exportação.
17. Manifestos.
18. Testes.
19. Skills.
20. Sistema de validação.

Produzir matriz:

| Componente | Caminho | Responsabilidade | Reutilizável? | Alteração necessária |
| --- | --- | --- | --- | --- |
| | | | | |

Identificar:

- Duplicações.
- Sobreposição de responsabilidades.
- Módulos extensíveis.
- Contratos que precisam ser preservados.
- Dependências circulares.
- Pontos de integração.
- Limitações.

**Não criar um segundo sistema de templates ou presets se o existente puder ser estendido corretamente.**

O projeto deve continuar com uma arquitetura coerente.

---

# 8. FASE D — SKILLS E CAPACIDADES EXISTENTES

Inventariar as skills audiovisuais e de desenvolvimento disponíveis.

Consultar, quando presentes:

- `campaign-factory`
- `creative-director`
- `brand-visual-compliance`
- `motion-quality-reviewer`
- `hyperframes-animation`
- `hyperframes-core`
- `hyperframes-cli`
- `storyboard-motion-director`
- `registry-scout`
- Skills de arquitetura e qualidade de código.
- Skills de testes.
- Skills de revisão de interface.

Ler os arquivos `SKILL.md`.

Aplicar as metodologias pertinentes.

Não instalar novas skills ou componentes apenas para cumprir uma lista.

Registrar:

| Skill | Aplicação | Artefato ou evidência |
| --- | --- | --- |
| | | |

A finalidade é reutilizar os recursos existentes da fábrica.

---

# 9. FASE E — DESENHO DA ARQUITETURA DE PRESETS

Definir uma arquitetura modular capaz de suportar diversos presets comerciais.

A arquitetura deve separar claramente:

## E.1 — Definição do preset

Descreve:

- Identificador.
- Versão.
- Nome comercial.
- Descrição.
- Categoria.
- Formatos compatíveis.
- Motor.
- Requisitos.
- Estrutura de cenas.
- Slots de mídia.
- Campos configuráveis.
- Valores padrão.
- Restrições.
- Identidade visual.
- Recursos de movimento.
- Preview.
- Proveniência.
- Compatibilidade de versão.

## E.2 — Instância da campanha

Contém os dados escolhidos para uma campanha específica:

- ID da campanha.
- ID do preset.
- Versão do preset.
- Tenant.
- Formato.
- Títulos.
- Subtítulos.
- Mídias.
- CTA.
- Narração.
- Configurações autorizadas.
- Estado de produção.
- Referências de proveniência.

## E.3 — Instanciador

Responsável por receber uma definição confiável de preset e dados validados de campanha, produzindo os artefatos necessários.

Deverá:

- Validar parâmetros.
- Validar slots de mídia.
- Resolver identidade.
- Preparar assets.
- Gerar composição.
- Gerar sidecars.
- Gerar ou adaptar VideoRequest.
- Preparar manifesto.
- Calcular hashes.
- Preservar rastreabilidade.

Não deverá executar código arbitrário fornecido pelo usuário.

## E.4 — Registro ou catálogo

Responsável por disponibilizar:

- Presets instalados.
- Versões.
- Metadados.
- Compatibilidade.
- Categorias.
- Status.
- Preview.

## E.5 — Integração com o Studio

Responsável por permitir que o operador:

- Localize o preset.
- Visualize sua descrição.
- Selecione o formato.
- Preencha parâmetros.
- Selecione mídias.
- Crie uma campanha.
- Reabra o trabalho criado.
- Valide.
- Gere preview.
- Exporte.

## E.6 — Motor de render

Continuar utilizando os mecanismos oficiais existentes.

Não acoplar o catálogo diretamente à implementação interna do navegador.

Não criar outra fila de renderização.

Não criar outro sistema de trabalhos persistentes.

Não duplicar o sistema de manifestos.

Produzir um diagrama da arquitetura proposta e confrontá-lo com a arquitetura atual.

Registrar as decisões técnicas relevantes antes da implementação.

---

# 10. FASE F — CONTRATO DO PRESET

Criar ou estender um schema formal para presets.

Os nomes abaixo são sugestões.

Adaptar ao padrão real do projeto:

```text
PresetDefinition
PresetVersion
PresetMetadata
PresetParameter
PresetMediaSlot
PresetScene
PresetInstance
PresetValidationResult
PresetBuildResult
```

Não criar abstrações desnecessárias.

O contrato deve possuir validação explícita.

## F.1 — Metadados

Campos esperados:

```json
{
  "id": "saas-product-showcase",
  "version": "1.0.0",
  "name": "SaaS Product Showcase",
  "category": "product-showcase",
  "description": "Demonstração comercial de software",
  "renderer": "hyperframes",
  "status": "active"
}
```

Este JSON é ilustrativo.

Não tratar como schema aprovado antes de confrontá-lo com os contratos existentes.

## F.2 — Compatibilidade

Declarar:

- Versão mínima ou intervalo compatível do runtime.
- Formatos suportados.
- Resolução.
- FPS.
- Duração.
- Capacidades necessárias.
- Dependências.
- Limitações.

Na primeira versão, implementar somente os formatos realmente homologados.

Não anunciar suporte a feed quadrado, horizontal, Stories ou outros formatos sem validação correspondente.

## F.3 — Campos configuráveis

Definir:

- Tipo.
- Obrigatoriedade.
- Comprimento máximo.
- Valores padrão.
- Restrições.
- Mensagem de erro.
- Cena associada.
- Regra de exibição.
- Possibilidade de edição.

Evitar valores arbitrários que quebrem a composição.

## F.4 — Slots de mídia

Cada slot deve declarar:

- Identificador.
- Finalidade.
- Tipos aceitos.
- Dimensões recomendadas.
- Proporção.
- Duração, quando aplicável.
- Requisitos de proveniência.
- Estratégia de recorte.
- Comportamento na ausência de mídia.
- Obrigatoriedade.

Não aceitar silenciosamente mídias incompatíveis.

## F.5 — Versionamento

O preset deve possuir versão explícita.

Uma campanha criada com determinada versão deve continuar vinculada a essa versão.

Atualizar o preset não pode alterar automaticamente campanhas antigas.

Prever estados coerentes, como:

- Ativo.
- Experimental.
- Descontinuado.

Somente implementar estados necessários e suportados pela arquitetura atual.

---

# 11. FASE G — IMPLEMENTAÇÃO DO PRIMEIRO PRESET

Implementar:

**SaaS Product Showcase v1**

Utilizar a composição do candidato C como referência.

Preservar a campanha original.

Não transformar a pasta da R4.1 diretamente em uma estrutura compartilhada e mutável.

Criar uma definição reutilizável separada.

## G.1 — Estrutura narrativa

Preferencialmente cinco cenas.

### Cena 1 — Hook comercial

Campos sugeridos:

- Categoria.
- Título principal.
- Texto de destaque.
- Subtítulo.
- Mídia de introdução.
- Narração.

Comportamento:

- Revelação tipográfica.
- Entrada de camadas.
- Introdução visual do produto.
- Permanência adequada para leitura.

### Cena 2 — Demonstração principal

Campos sugeridos:

- Título.
- Subtítulo.
- Captura principal.
- Região de destaque.
- Texto demonstrativo.
- Narração.

Comportamento:

- Entrada da interface.
- Destaque visual.
- Aproximação controlada.
- Estabilização.

### Cena 3 — Recursos ou filtros

Campos sugeridos:

- Título.
- Texto auxiliar.
- Mídias de detalhe.
- Rótulos.
- Narração.

Comportamento:

- Revelação sequencial.
- Hierarquia clara.
- Destaque direcionado.

### Cena 4 — Benefício ou estado operacional

Campos sugeridos:

- Título.
- Dois elementos de demonstração.
- Rótulos.
- Informações auxiliares.
- Narração.

Comportamento:

- Entrada de cartões.
- Destaque.
- Alternância ou composição simultânea.
- Transição entre informações.

### Cena 5 — Encerramento

Campos sugeridos:

- Identidade da marca.
- CTA.
- Domínio.
- Texto de apoio.
- Narração.

Comportamento:

- Revelação da marca.
- Destaque do CTA.
- Permanência para leitura.

## G.2 — Duração

Utilizar inicialmente o timing comprovado da R4.1.

Duração de referência: 25 segundos.

Não implementar timeline totalmente editável nesta missão.

Permitir alteração de duração apenas se os contratos e o sistema de animação suportarem isso com segurança e testes adequados.

Se necessário, manter timing fixo na primeira versão e declarar a limitação.

## G.3 — Motion design

Preservar padrões úteis:

- Transform.
- Opacity.
- Stagger.
- Reveal.
- Push-in.
- Highlight.
- Focus.
- Transições controladas.

As animações devem continuar determinísticas e sincronizadas com a timeline HyperFrames.

Não introduzir dependências de tempo real, chamadas externas ou efeitos não reproduzíveis.

## G.4 — Flexibilidade editorial

O preset não pode conter permanentemente informações específicas da campanha R4, como:

- Agenda por profissional.
- Mariana Silva.
- Ana Souza.
- Studio Bella.
- Confirmado.
- Concluído.
- Horários.
- Datas da demonstração.
- Títulos específicos.

Esses elementos devem vir dos parâmetros e mídias da instância, quando aplicáveis.

A identidade do tenant deve ser resolvida pelos contratos oficiais, não por duplicação de configurações em cada template.

---

# 12. FASE H — PARAMETRIZAÇÃO SEGURA

Implementar parametrização sem permitir injeção de código.

Este é um requisito de segurança fundamental.

## H.1 — Textos

Os textos fornecidos pelo operador devem ser tratados como dados.

Não interpolar diretamente conteúdo não confiável em:

- HTML executável.
- Tags script.
- CSS arbitrário.
- Expressões JavaScript.
- Seletores dinâmicos inseguros.
- Templates executáveis.
- Comandos de shell.

Utilizar mecanismos de escape, serialização e atribuição segura compatíveis com o runtime.

Testar textos contendo:

- Aspas simples.
- Aspas duplas.
- Acentos.
- Cedilha.
- Caracteres especiais.
- Quebras de linha.
- Sequências parecidas com HTML.
- Sequências parecidas com JavaScript.
- URLs malformadas.
- Strings excessivamente longas.

## H.2 — Overflow

Definir limites para os campos de texto.

Avaliar:

- Comprimento.
- Quantidade de linhas.
- Legibilidade.
- Escala mínima.
- Quebra.
- Áreas seguras.

Não reduzir indefinidamente a tipografia para acomodar conteúdo excessivo.

Quando um texto ultrapassar o limite aceitável, informar o operador e solicitar redução.

## H.3 — Mídias

Validar:

- Tipo real do arquivo.
- Extensão.
- Dimensões.
- Tamanho.
- Integridade.
- Compatibilidade.
- Localização autorizada.
- Proveniência.

Não permitir acesso arbitrário ao filesystem.

Não permitir path traversal.

Verificar caminhos absolutos, relativos, junctions e symlinks conforme a política existente.

A pendência histórica R7 não está autorizada como investigação estrutural independente, mas o novo código não pode introduzir ou ignorar esse vetor de acesso.

## H.4 — URLs

Validar o CTA conforme os guardrails do tenant.

Não permitir esquemas executáveis ou protocolos não autorizados.

Não transformar o preset em ferramenta de download arbitrário de arquivos remotos.

## H.5 — Código confiável

A composição base deve ser parte confiável e versionada do projeto.

O operador pode fornecer parâmetros e mídias autorizadas.

Não pode fornecer scripts arbitrários para execução pelo navegador de renderização.

---

# 13. FASE I — HASHES, ALLOWLIST E INTEGRIDADE

Esta fase é crítica.

A R4.1 utilizou um projeto nativo cujo conteúdo foi registrado por hash na allowlist do tenant.

Uma composição parametrizada pode gerar conteúdos diferentes a cada campanha.

Não resolver esse problema simplesmente:

- Removendo o controle de hash.
- Aceitando qualquer projeto nativo.
- Adicionando automaticamente hashes desconhecidos à allowlist global.
- Desativando guardrails.
- Ignorando a validação de proveniência.
- Permitindo que a interface autorize scripts arbitrários.
- Alterando testes para aceitar qualquer valor.

Investigar o contrato atual de `nativeProject`, a função de preparação e a política de hashes.

## I.1 — Separação de confiança

Avaliar uma arquitetura que diferencie:

**Template confiável:** composição base aprovada e versionada.

**Parâmetros de campanha:** dados validados fornecidos pelo operador.

**Instância gerada:** artefato derivado do template confiável.

**Manifesto:** registro dos elementos utilizados e de sua integridade.

A solução exata deve ser fundamentada nos contratos existentes.

## I.2 — Proveniência da instância

Registrar, quando aplicável:

- ID e versão do preset.
- Hash do template.
- Hash dos parâmetros canônicos.
- Hash das mídias.
- Identidade do tenant.
- Hash da composição gerada.
- Versão do runtime.
- Versão do instanciador.
- Identificador do trabalho.

## I.3 — Determinismo

A mesma definição, com os mesmos parâmetros e as mesmas mídias, deverá produzir uma composição equivalente e, quando previsto pelo contrato, os mesmos hashes.

Separar metadados voláteis, como timestamps, do conteúdo utilizado no cálculo de integridade, quando apropriado.

Testar estabilidade:

- Windows.
- Linux.
- LF.
- CRLF.
- Configurações diferentes de `core.autocrlf`.
- Ordem de campos.
- Serialização.

Preservar as proteções introduzidas pela R4.1 em `.gitattributes`.

Não presumir que o MP4 necessariamente será byte-idêntico em plataformas diferentes.

## I.4 — Bloqueio seguro

Se a arquitetura atual não oferecer um caminho seguro para autorizar instâncias derivadas, implementar somente uma extensão explicitamente controlada e testada, ou registrar o bloqueio.

Não sacrificar segurança para concluir a demonstração.

---

# 14. FASE J — IMPLEMENTAÇÃO DO CATÁLOGO

Implementar ou estender um catálogo de presets.

O catálogo deve ser capaz de informar:

- Quais presets existem.
- Qual versão está disponível.
- Qual categoria.
- Quais formatos são aceitos.
- Quais campos podem ser configurados.
- Quais mídias são necessárias.
- Qual motor será utilizado.
- Quais limitações existem.
- Qual preview está disponível.

A localização dos presets deve seguir a convenção arquitetural do projeto.

Não criar múltiplas fontes de verdade.

## J.1 — Expansão futura

A arquitetura deverá permitir acrescentar posteriormente:

- Motion Typography.
- Beauty Commercial.
- App Feature Showcase.
- Feature Comparison.
- Product Launch.
- Tutorial de Produto.
- Institucional Animado.
- Apresentação de Serviços.

Não implementar esses presets agora.

Não exibir modelos fictícios como disponíveis para produção.

Não criar cards funcionais que apontem para recursos inexistentes.

A biblioteca da R4.2 deve conter apenas presets reais e utilizáveis.

---

# 15. FASE K — INTEGRAÇÃO COM O VIDEO STUDIO

Implementar a interface mínima necessária para utilizar o preset sem escrever código.

Não redesenhar toda a interface do Studio.

Consultar:

- Sistema visual.
- Componentes existentes.
- Navegação.
- Estados.
- Formulários.
- Padrões de interação.
- Acessibilidade.
- Mensagens de erro.

## K.1 — Biblioteca de presets

Criar ou estender uma área onde o operador possa visualizar o primeiro preset.

Nome sugerido em português:

**Modelos comerciais**

Informações desejadas no card:

- Nome.
- Descrição.
- Preview.
- Categoria.
- Formato.
- Duração.
- Motor.
- Versão.
- Ação para utilizar.

Exemplo conceitual:

```text
SaaS Product Showcase

Apresente funcionalidades de um software
com capturas reais, motion design e CTA.

Vertical 9:16
25 segundos
5 cenas
HyperFrames

[Utilizar modelo]
```

Não fixar essa apresentação se os componentes atuais recomendarem outra abordagem.

## K.2 — Criação de trabalho

Ao selecionar o preset, abrir o fluxo de configuração.

Campos mínimos:

- Nome do trabalho.
- Tenant.
- Formato.
- Títulos.
- Textos auxiliares.
- Mídias.
- CTA.
- Narração.

O operador deverá receber mensagens compreensíveis sobre campos obrigatórios e limitações.

## K.3 — Configuração das cenas

Permitir visualizar e configurar as cinco cenas.

Exibir:

- Nome da cena.
- Finalidade.
- Duração.
- Campos de texto.
- Slots de mídia.
- Narração.
- Estado de validação.

Na primeira versão, não é necessário construir uma timeline visual completa.

## K.4 — Mídias

Reutilizar a biblioteca ou o sistema de seleção existente.

Quando permitido:

- Selecionar arquivo.
- Substituir mídia.
- Visualizar miniatura.
- Verificar compatibilidade.
- Identificar dimensões.
- Consultar estado.

Evitar duplicar o sistema de upload e gerenciamento de assets.

## K.5 — Preview

Disponibilizar preview utilizando as capacidades atuais.

Distinguir claramente:

- Miniatura do preset.
- Preview estático da instância.
- Preview animado.
- Render final.

Não apresentar uma miniatura estática como prova de reprodução da composição personalizada.

## K.6 — Exportação

Integrar com o fluxo oficial.

O operador deve conseguir iniciar a exportação do preset pelo Video Studio.

Não depender de comandos manuais para operações normais da campanha.

## K.7 — Mensagens de erro

Tratar:

- Mídia ausente.
- Mídia inválida.
- Texto excedente.
- Formato incompatível.
- Falha de proveniência.
- Falha de compilação.
- Runtime indisponível.
- Chrome indisponível.
- Falha de render.
- Problema de persistência.

Mensagens voltadas ao usuário devem ser claras.

Logs técnicos devem continuar disponíveis para diagnóstico.

---

# 16. FASE L — PERSISTÊNCIA E REABERTURA

A R4.1 identificou que a criação de trabalhos com projetos nativos dependia da API e que um trabalho órfão não podia ser recuperado normalmente pela interface.

A R4.2 deve tratar o fluxo de persistência especificamente para trabalhos criados pelo primeiro preset.

## L.1 — Identidade persistente

Cada trabalho deve registrar:

- ID.
- Tenant.
- Preset.
- Versão.
- Parâmetros.
- Mídias.
- Estado.
- Referência da composição.
- Histórico necessário.
- Manifesto.

Reutilizar o contrato de trabalho existente.

Não criar banco de dados paralelo.

## L.2 — Reabertura

Testar:

1. Criar trabalho pela interface.
2. Preencher campos.
3. Salvar.
4. Fechar o Studio.
5. Reiniciar o servidor.
6. Reabrir o Studio.
7. Localizar o trabalho.
8. Reabrir.
9. Confirmar parâmetros.
10. Confirmar mídias.
11. Continuar a edição.
12. Validar exportação.

## L.3 — Recuperação

Quando um trabalho não estiver disponível:

- Identificar o estado.
- Informar a causa.
- Não apagar automaticamente arquivos.
- Não adotar trabalhos arbitrários de outros tenants.
- Não restaurar projetos nativos desconhecidos.

Caso a recuperação geral de trabalhos órfãos exija alteração estrutural, documentar para a R4.3.

## L.4 — Escopo da R4.3

A R4.2 não precisa implementar:

- Editor visual completo.
- Importação arbitrária de projetos nativos.
- Recuperação universal de trabalhos antigos.
- Editor gráfico de timelines.
- Criação visual de novos presets.
- Marketplace de templates.

Essas capacidades poderão ser tratadas posteriormente.

---

# 17. FASE M — CONSISTÊNCIA ENTRE FILA E EXPORTAÇÃO

A R4 produziu duas saídas com comportamentos diferentes:

- Candidato A: adaptador `local-pipeline`.
- Candidato B: HyperFrames real.

O candidato A não representava integralmente a composição visual do candidato B.

Na R4.2, investigar como o Studio escolhe o motor em:

- Preview.
- Exportação.
- Fila.
- Render local.
- Processamento de trabalhos.

O operador não deve selecionar um preset HyperFrames e receber silenciosamente uma composição simplificada produzida por outro adaptador.

## M.1 — Motor explícito

Para o primeiro preset:

- Informar o motor previsto.
- Utilizar HyperFrames na produção homologada.
- Preservar a identidade da composição.

## M.2 — Fallback

Se existir fallback autorizado:

- Não ocultar sua utilização.
- Identificar a diferença de capacidade.
- Não apresentar saída degradada como equivalente à composição nativa.

Se o fallback não preservar o significado visual, bloquear essa modalidade para o preset ou exigir uma decisão explícita conforme as regras existentes.

## M.3 — Testes

Confirmar que:

- A seleção do preset resolve o motor correto.
- O trabalho preserva essa associação.
- A reabertura não altera o motor.
- A exportação produz a composição esperada.
- O manifesto informa o motor efetivamente utilizado.

---

# 18. FASE N — HOMOLOGAÇÃO DA REUTILIZAÇÃO

Esta é a principal fase de aceitação.

Não basta criar um template que reproduza somente a campanha R4.1.

É necessário comprovar que o mesmo preset consegue produzir campanhas diferentes.

## N.1 — Cenário 1: reprodução de referência

Criar uma instância do preset utilizando os parâmetros e as mídias equivalentes ao candidato C.

Objetivo:

Verificar que o novo sistema preserva os elementos essenciais da composição original.

Comparar:

- Estrutura.
- Identidade.
- Tipografia.
- Layout.
- Destaques.
- Movimento.
- Timing.
- CTA.
- Narração.
- Especificações técnicas.

Não exigir igualdade byte a byte do MP4 caso a nova arquitetura utilize estruturas equivalentes, mas não idênticas.

Qualquer diferença visual relevante deve ser registrada.

## N.2 — Cenário 2: nova instância independente

Criar uma segunda campanha usando o mesmo preset, porém com conteúdo diferente.

Escolher uma funcionalidade verificável do Marca Salão, por exemplo:

- Organização dos serviços.
- Gestão de profissionais.
- Cadastro e gestão de clientes.
- Outra funcionalidade comprovadamente disponível.

Não escolher uma funcionalidade apenas por parecer interessante.

Verificar evidências.

Se as mídias disponíveis não permitirem uma demonstração comercial verdadeira, utilizar um cenário técnico sintético claramente identificado e não classificá-lo como campanha comercial.

## N.3 — Restrições do segundo cenário

A criação deve ocorrer sem:

- Alterar HTML.
- Alterar JavaScript.
- Alterar CSS.
- Modificar timelines.
- Modificar o schema do preset.
- Alterar manualmente a allowlist global.
- Copiar integralmente a implementação do preset.
- Criar outro template exclusivo.

Se algum desses procedimentos for necessário, a reutilização não está plenamente homologada.

## N.4 — Teste operacional

Executar o fluxo normal pelo Video Studio:

```text
Abrir Studio
→ Selecionar preset
→ Criar trabalho
→ Preencher campos
→ Selecionar mídias
→ Validar
→ Visualizar
→ Salvar
→ Reabrir
→ Exportar
→ Conferir arquivos
```

Registrar todas as intervenções técnicas.

O fluxo ideal da segunda campanha não deve depender de requisições HTTP manuais, scripts personalizados ou edição de arquivos internos.

## N.5 — Testes negativos

Executar cenários com:

- Campo obrigatório vazio.
- Texto longo demais.
- Mídia ausente.
- Formato incorreto.
- Arquivo inválido.
- ID de preset inexistente.
- Versão incompatível.
- Projeto modificado indevidamente.
- Tenant incompatível.
- Caminho de mídia não autorizado.

A validação deve impedir geração ou execução insegura.

---

# 19. FASE O — TESTES AUTOMATIZADOS

Criar testes proporcionais ao escopo.

Não utilizar apenas testes superficiais de existência de arquivos.

## O.1 — Testes unitários

Cobrir:

- Schema.
- Registro de presets.
- Validação de parâmetros.
- Valores padrão.
- Validação de slots.
- Escape de texto.
- Serialização.
- Determinismo.
- Hashes.
- Compatibilidade.
- Instanciação.
- Erros.

## O.2 — Testes de integração

Cobrir:

- API de catálogo, quando existente.
- Criação de trabalho.
- Persistência.
- Reabertura.
- Instanciação.
- Geração de VideoRequest.
- Associação com HyperFrames.
- Manifesto.
- Exportação.

## O.3 — Testes de interface

Cobrir:

- Listagem do preset.
- Seleção.
- Formulário.
- Campos obrigatórios.
- Substituição de mídia.
- Mensagens de erro.
- Salvamento.
- Reabertura.
- Preview.
- Exportação.

Utilizar a infraestrutura de testes de navegador já existente, quando disponível.

## O.4 — Testes de segurança

Cobrir:

- Injeção de HTML.
- Injeção de JavaScript.
- Path traversal.
- Caminhos absolutos indevidos.
- Junctions e symlinks conforme aplicável.
- Arquivos incompatíveis.
- URLs não autorizadas.
- Manipulação de hashes.
- Alteração não autorizada de composição.
- Isolamento entre tenants.

## O.5 — Regressão

Preservar:

- R4.
- R4.1.
- NS-001.
- Composições nativas anteriores.
- Exportação tradicional.
- Trabalhos antigos.
- Fila.
- Catálogos.
- Contratos.
- Manifestos.
- Guardrails.

Não aceitar regressão em funcionalidades existentes para disponibilizar o novo preset.

## O.6 — Suítes gerais

Executar os comandos oficialmente documentados, conforme disponibilidade e escopo.

Referências conhecidas:

```bash
python tools/run_tests.py --smoke --json
python tools/run_tests.py --fast --json
```

Confirmar os comandos reais antes de executar.

Executar build e testes pertinentes da plataforma.

Não alterar thresholds ou remover testes para obter resultados verdes.

---

# 20. FASE P — RENDERIZAÇÕES REAIS

Após concluir a implementação e os previews, executar renderizações reais controladas.

Preferencialmente:

- Uma renderização da instância de referência.
- Uma renderização da nova instância.

Justificar qualquer tentativa adicional.

Utilizar:

- HyperFrames oficialmente integrado.
- Sessão desktop interativa no Windows.
- Sandbox habilitado.
- FFmpeg e FFprobe autorizados.
- Runtime fixado.
- Configuração validada.

Se ocorrer novamente o bloqueio histórico do Chrome:

- Preservar evidências.
- Verificar o contexto.
- Não declarar a causa-raiz corrigida.
- Não repetir tentativas equivalentes.
- Não desativar mecanismos de segurança.
- Não substituir silenciosamente o motor.
- Registrar o bloqueio real.

Validar:

- MP4.
- Resolução.
- FPS.
- Duração.
- Codec.
- Frames.
- Ausência de áudio.
- Integridade.
- Narração.
- Manifesto.
- Hashes.

A política VIDEO CLEAN permanece obrigatória.

---

# 21. FASE Q — QA VISUAL E CRIATIVO

Avaliar se a transformação da campanha em preset preservou a qualidade criativa do candidato C.

Verificar:

- Hook.
- Hierarquia.
- Distribuição de conteúdo.
- Legibilidade.
- Áreas seguras.
- Contraste.
- Proporções.
- Recortes.
- Motion design.
- Transições.
- CTA.
- Identidade visual.
- Consistência.
- Ausência de elementos fora do tempo.

Testar comprimentos diferentes de títulos dentro dos limites aceitos.

Testar mídias compatíveis com dimensões distintas, quando o contrato permitir.

## Q.1 — Qualidade mínima

O novo preset não deve produzir vídeos visualmente piores apenas porque passou a ser parametrizado.

Registrar comparativo entre:

- Candidato C original.
- Instância de referência do preset.
- Segunda instância.

## Q.2 — Limitações criativas

O candidato C ainda apresenta oportunidades de melhoria, especialmente:

- Espaços vazios.
- Variedade entre cenas.
- Profundidade visual.
- Contextualização do universo de beleza.

Não tentar resolver todas essas questões simultaneamente nesta missão.

A prioridade é estabelecer a arquitetura reutilizável.

Melhorias criativas adicionais poderão resultar em uma versão futura do preset.

---

# 22. FASE R — EXPERIÊNCIA DO OPERADOR

Executar uma avaliação objetiva da autonomia conquistada.

Classificar cada etapa:

| Operação | Antes da R4.2 | Depois da R4.2 | Evidência |
| --- | --- | --- | --- |
| Escolher composição | | | |
| Criar campanha | | | |
| Configurar títulos | | | |
| Configurar narração | | | |
| Substituir mídias | | | |
| Configurar CTA | | | |
| Validar | | | |
| Gerar preview | | | |
| Salvar | | | |
| Reabrir | | | |
| Exportar | | | |
| Localizar arquivos | | | |

Classificar cada operação como:

- Totalmente operável pela interface.
- Operável pela interface com limitações.
- Dependente da API.
- Dependente do terminal.
- Dependente de edição de código.
- Não implementada.

Não atribuir porcentagens arbitrárias de prontidão.

Caso utilize uma métrica de autonomia, declarar seu denominador e metodologia.

Exemplo:

- 12 operações definidas.
- 10 executáveis pela interface.
- 2 dependentes de procedimento técnico.
- Cobertura operacional: 10/12.

A execução automatizada do agente comprova o funcionamento técnico, não substitui a homologação humana pelo titular.

---

# 23. FASE S — ENTREGAS FÍSICAS

Criar:

`<RAIZ>/.workspace/entregas/r42/`

Organização sugerida:

```text
r42/
  LEIA-ME.md
  01-preset/
    definicao-preset.json
    descricao.md
    preview.png
  02-instancia-referencia/
    referencia.mp4
    narracao.txt
    manifesto.json
  03-instancia-nova/
    nova-campanha.mp4
    narracao.txt
    manifesto.json
  04-comparativos/
    comparativo-visual.png
    comparativo.md
  05-interface/
    biblioteca-presets.png
    configuracao-campanha.png
    trabalho-reaberto.png
    exportacao.png
  06-validacoes/
    resultados-testes.json
    checklist.md
  HASHES-SHA256.txt
```

Adaptar à estrutura oficial.

Não criar cópias desnecessárias de artefatos grandes.

Não versionar MP4 automaticamente.

Antes de informar os caminhos:

- Confirmar existência.
- Verificar tamanho.
- Validar integridade.
- Calcular hash.
- Confirmar abertura ou decodificação.
- Verificar o manifesto.

Informar caminhos absolutos reais.

Não presumir que uma entrega realizada dentro da worktree está automaticamente disponível na `.workspace` da raiz principal.

---

# 24. FASE T — DOCUMENTAÇÃO

Documentar a nova capacidade.

Criar ou atualizar, conforme arquitetura existente:

## T.1 — Guia do operador

Como:

- Abrir o Studio.
- Localizar o preset.
- Criar campanha.
- Configurar textos.
- Substituir mídias.
- Validar.
- Gerar preview.
- Reabrir.
- Exportar.
- Localizar a entrega.

Utilizar linguagem compreensível para pessoas que não precisam programar.

## T.2 — Guia técnico

Documentar:

- Arquitetura.
- Schemas.
- Registro.
- Instanciação.
- Segurança.
- Hashes.
- Proveniência.
- Persistência.
- Compatibilidade.
- Testes.

## T.3 — Guia para criação de novos presets

Documentar o procedimento técnico para adicionar futuramente outro preset.

Descrever:

1. Definição.
2. Composição.
3. Parâmetros.
4. Slots.
5. Motion.
6. Identidade.
7. Validações.
8. Registro.
9. Testes.
10. Homologação.

Não criar um processo excessivamente burocrático.

O objetivo é facilitar expansão organizada.

## T.4 — Atualização de contexto

Atualizar os documentos canônicos necessários à continuidade.

Distinguir claramente:

- Funcionalidade implementada.
- Funcionalidade validada.
- Limitação.
- Proposta futura.
- Aprovação humana pendente.

Não criar documentação repetida para registrar o mesmo estado em diversos locais sem necessidade.

---

# 25. FASE U — GIT, COMMITS E PR

Manter alterações organizadas.

Sugestões de commits:

```text
feat(presets): implementa contrato e registro de presets comerciais

feat(presets): adiciona instanciador seguro de composicoes nativas

feat(presets): implementa SaaS Product Showcase v1

feat(studio): integra selecao e configuracao de presets

fix(studio): preserva instancia de preset na reabertura do trabalho

test(presets): cobre integridade seguranca e reutilizacao

docs(presets): documenta operacao e extensibilidade
```

Adaptar ao escopo efetivamente produzido.

Não criar commits artificiais.

Antes do push:

- Revisar diff.
- Executar `git diff --check`.
- Verificar arquivos gerados.
- Excluir do staging caches e temporários.
- Conferir credenciais.
- Conferir dados pessoais.
- Verificar tamanhos.
- Conferir testes.
- Conferir escopo.

Fazer push normal.

Criar PR Draft própria.

Se ainda houver dependência da PR #59, utilizar sua branch como base da nova PR.

Registrar a cadeia:

```text
main
  └─ PR #58 — R4
       └─ PR #59 — R4.1
            └─ Nova PR — R4.2
```

Essa cadeia representa a estratégia esperada enquanto as PRs anteriores permanecerem abertas e dependentes.

Verificar o estado real antes de utilizá-la.

Não executar merge.

Não retirar o Draft sem autorização.

Não excluir branches.

Monitorar os workflows pertinentes e registrar os resultados, sem reiniciar jobs em andamento ou executar reruns automáticos indiscriminados.

---

# 26. FASE V — RELATÓRIO FINAL

Criar:

`<RAIZ>/.workspace/logs/r42/RELATORIO-R42-PRESETS-COMERCIAIS.md`

Estrutura obrigatória:

## V.1 — Estado inicial

- Base.
- Branch.
- PRs.
- Ambiente.
- Dependências.

## V.2 — Auditoria arquitetural

- Componentes reutilizados.
- Duplicações evitadas.
- Limitações identificadas.

## V.3 — Arquitetura implementada

- Diagrama.
- Responsabilidades.
- Contratos.
- Integrações.

## V.4 — Preset

- Nome.
- ID.
- Versão.
- Cenas.
- Campos.
- Mídias.
- Movimento.

## V.5 — Instanciação

- Processo.
- Determinismo.
- Validação.
- Proveniência.

## V.6 — Segurança

- Modelo de confiança.
- Parametrização.
- Hashes.
- Allowlist.
- Isolamento.
- Testes negativos.

## V.7 — Video Studio

- Interface.
- Criação.
- Configuração.
- Preview.
- Persistência.
- Reabertura.
- Exportação.

## V.8 — Homologação

- Instância de referência.
- Segunda instância.
- Reutilização comprovada.
- Limitações.

## V.9 — Testes

- Unitários.
- Integração.
- Interface.
- Segurança.
- Regressão.
- CI.

## V.10 — QA audiovisual

- Qualidade visual.
- Qualidade técnica.
- Motion.
- Identidade.
- VIDEO CLEAN.

## V.11 — Experiência do operador

- Operações realizadas pela interface.
- Operações dependentes de API.
- Operações dependentes de terminal.
- Operações dependentes de código.

## V.12 — Entregas

- Caminhos.
- Tamanhos.
- Hashes.
- Evidências.

## V.13 — Git

- Commits.
- Branch.
- PR.
- Checks.

## V.14 — Pendências

- Limitações reais.
- Riscos.
- Próximos passos.
- Escopo recomendado da R4.3.

## V.15 — Handoff

- Worktrees.
- Processos.
- Artefatos.
- Continuidade.
- Preservações.

---

# 27. CRITÉRIOS DE ACEITE OBRIGATÓRIOS

## Arquitetura

- [ ] Arquitetura existente investigada.
- [ ] Sistema de presets existente reutilizado, quando aplicável.
- [ ] Ausência de duplicações desnecessárias.
- [ ] Definição separada da instância.
- [ ] Schema formal.
- [ ] Versionamento.
- [ ] Registro extensível.

## Primeiro preset

- [ ] SaaS Product Showcase v1 implementado.
- [ ] Cinco cenas ou estrutura equivalente justificada.
- [ ] Textos configuráveis.
- [ ] Mídias substituíveis.
- [ ] CTA configurável dentro das políticas.
- [ ] Narração configurável.
- [ ] Motion preservado.
- [ ] Identidade visual respeitada.

## Segurança

- [ ] Textos tratados como dados.
- [ ] Nenhuma execução arbitrária.
- [ ] Mídias validadas.
- [ ] Caminhos protegidos.
- [ ] Proveniência registrada.
- [ ] Integridade verificada.
- [ ] Guardrails preservados.
- [ ] Allowlist não enfraquecida.
- [ ] Testes negativos executados.

## Interface

- [ ] Preset disponível no Video Studio.
- [ ] Trabalho criado pela interface.
- [ ] Campos preenchidos pela interface.
- [ ] Mídias selecionadas pela interface.
- [ ] Preview disponível conforme capacidade.
- [ ] Validação compreensível.
- [ ] Salvamento funcional.
- [ ] Reabertura funcional.
- [ ] Exportação pelo motor correto.

## Reutilização

- [ ] Instância de referência criada.
- [ ] Segunda instância independente criada.
- [ ] Mesmo preset e mesma versão utilizados.
- [ ] Nenhuma edição de HTML para a segunda instância.
- [ ] Nenhuma edição de JavaScript para a segunda instância.
- [ ] Nenhuma alteração de timelines para a segunda instância.
- [ ] Nenhuma alteração manual da allowlist para a segunda instância.
- [ ] Ausência de duplicação integral do template.
- [ ] Renderizações validadas ou bloqueio comprovado.

## Qualidade

- [ ] Testes proporcionais aprovados.
- [ ] Regressões verificadas.
- [ ] Qualidade visual preservada.
- [ ] VIDEO CLEAN preservado.
- [ ] Narração separada.
- [ ] Manifestos válidos.
- [ ] Hashes conferidos.

## Governança

- [ ] Documentação atualizada.
- [ ] Worktree isolada.
- [ ] PR Draft preparada.
- [ ] PRs #51, #58 e #59 preservadas.
- [ ] Nenhum merge.
- [ ] Nenhum deploy.
- [ ] Nenhuma publicação.
- [ ] Nenhum serviço pago.
- [ ] Entregas localizadas.
- [ ] Relatório final concluído.

Marcar somente critérios efetivamente comprovados.

Uma etapa bloqueada não deve ser marcada como aprovada.

---

# 28. CONDIÇÕES DE NO-GO

Não declarar sucesso integral se:

1. O preset funcionar apenas com os dados originais da R4.1.
2. Cada nova campanha exigir edição manual de HTML.
3. Cada nova campanha exigir edição manual de JavaScript.
4. O operador precisar registrar hashes manualmente na allowlist.
5. A segurança tiver sido enfraquecida.
6. O trabalho não puder ser reaberto.
7. A interface apenas exibir um card sem fluxo funcional.
8. O segundo cenário depender de um template duplicado.
9. O motor utilizado não corresponder ao motor prometido.
10. O preview não representar o conteúdo selecionado.
11. A integridade dos artefatos não puder ser comprovada.
12. A implementação introduzir regressões relevantes.
13. Os resultados forem descritos como funcionais sem evidências.

Se houver bloqueio estrutural, entregar a parte segura e funcional e registrar exatamente o trabalho restante.

Não esconder limitações para cumprir a missão.

---

# 29. FORMATO OBRIGATÓRIO DA RESPOSTA FINAL

Apresentar:

# R4.2 — Presets Comerciais Reutilizáveis

1. Qual arquitetura foi implementada?
2. Quais módulos existentes foram reutilizados?
3. Foi necessário criar um novo sistema de presets?
4. Qual schema foi utilizado?
5. Qual é o ID e a versão do primeiro preset?
6. Quais campos podem ser configurados?
7. Quais mídias podem ser substituídas?
8. Como a composição é instanciada?
9. Como o sistema protege contra injeção de código?
10. Como os hashes e a allowlist são tratados?
11. O preset aparece no Studio?
12. O trabalho pode ser criado pela interface?
13. O operador consegue salvar e reabrir?
14. O operador consegue exportar?
15. A instância de referência foi produzida?
16. A segunda instância foi produzida?
17. Foi necessário alterar código para cada campanha?
18. Quais testes foram executados?
19. Quais regressões foram verificadas?
20. Quais limitações permanecem?
21. Quais commits e PR foram criados?
22. Onde estão os vídeos?
23. Onde está o guia do operador?
24. O que deve ser implementado na R4.3?

Apresentar tabela:

| Área | Estado | Evidência | Pendência |
| --- | --- | --- | --- |
| Arquitetura | | | |
| Schema | | | |
| Registro | | | |
| Instanciador | | | |
| Segurança | | | |
| Preset | | | |
| Motion | | | |
| Identidade | | | |
| Interface | | | |
| Persistência | | | |
| Reabertura | | | |
| Preview | | | |
| Exportação | | | |
| Reutilização | | | |
| Testes | | | |
| CI | | | |
| Documentação | | | |

Apresentar também:

| Operação | Interface | API manual | Terminal | Código |
| --- | --- | --- | --- | --- |
| Criar campanha | | | | |
| Escolher preset | | | | |
| Configurar textos | | | | |
| Substituir mídias | | | | |
| Configurar narração | | | | |
| Validar | | | | |
| Preview | | | | |
| Salvar | | | | |
| Reabrir | | | | |
| Exportar | | | | |

Parecer final:

- GO — PRESET REUTILIZÁVEL HOMOLOGADO TECNICAMENTE.
- GO COM RESSALVAS — FUNCIONALIDADE PARCIALMENTE HOMOLOGADA.
- NO-GO — REUTILIZAÇÃO OU SEGURANÇA BLOQUEADA.

Separar a homologação técnica da avaliação comercial e da autorização de publicação.

---

# 30. DIRETRIZ DE DESENVOLVIMENTO E AUTONOMIA

Esta missão é mais abrangente que as anteriores.

O titular autoriza o agente a desenvolver os módulos necessários, realizar testes, corrigir defeitos diretamente relacionados, investigar falhas e implementar a integração mínima completa do primeiro preset.

Não interromper por decisões técnicas triviais.

Quando houver duas alternativas válidas, escolher a que:

1. Reutilize mais da arquitetura existente.
2. Introduza menos duplicação.
3. Preserve segurança.
4. Facilite manutenção.
5. Tenha melhor cobertura de testes.
6. Melhore a autonomia do operador.
7. Seja compatível com futuros presets.
8. Reduza complexidade desnecessária.

Registrar decisões relevantes tomadas autonomamente.

Se uma alteração de arquitetura representar risco significativo, mudança de contrato público ou impacto em funcionalidades não relacionadas, delimitar o problema e não exceder a autorização.

Priorizar uma implementação completa e funcional do primeiro preset em vez de diversas implementações incompletas.

---

# INSTRUÇÃO FINAL DO TITULAR

O objetivo desta missão não é simplesmente criar mais uma composição HyperFrames.

O objetivo é transformar a fábrica Marca Salão Marketing em uma plataforma capaz de reutilizar inteligência criativa e padrões audiovisuais.

A partir do trabalho realizado na R4.1, precisamos construir um modelo que possa ser selecionado, configurado, salvo, reaberto e exportado, sem reconstruir manualmente a composição a cada campanha.

A prova principal será produzir duas instâncias distintas utilizando o mesmo preset.

Não comprometa segurança, integridade, qualidade visual ou governança para alcançar esse objetivo.

Preserve os trabalhos anteriores.

Não execute merge.

Não publique campanhas.

Não utilize serviços pagos.

Trabalhe autonomamente até entregar a implementação, os testes, as evidências e o relatório final.

**MISSÃO R4.2: TRANSFORMAR O CANDIDATO C EM UMA CAPACIDADE REUTILIZÁVEL DA FÁBRICA MARCA SALÃO MARKETING.**

Inicie pelo preflight, investigue a arquitetura existente, desenvolva o sistema de presets, integre o primeiro modelo ao Video Studio e comprove a reutilização por meio de duas instâncias independentes.