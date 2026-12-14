# MKT-FUTURE-REANIMATE-001 — Pesquisa futura de captura e comparação de animações

- **Status:** backlog futuro / proposta não aprovada para implementação
- **Data do registro:** 03/12/2026
- **Prioridade sugerida:** P2 (após fechamento da PR #50 e homologação operacional v1)
- **Tipo:** estudo técnico + prova de conceito isolada; não é decisão de adoção
- **Referência externa:** [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) — skill `reanimate`, licença MIT informada no repositório
- **Arquitetura vigente:** [MKT-VIDEO-003 — HyperFrames como motor principal](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md)
- **Responsável pela autorização futura:** titular do projeto

> **Fronteira explícita:** este documento apenas registra uma oportunidade de evolução. Não autoriza instalação, atualização de dependências, importação de scripts, implementação, nova versão de vídeo, publicação, deploy, serviços pagos, alteração de PR ou adoção de outro motor. A operação corrente de finalização e homologação do Marca Salão tem prioridade.

## 1. Motivação e hipótese de valor

A skill externa `reanimate` propõe capturar uma animação de referência (site ao vivo, gravação, vídeo, GIF ou arquivo Lottie), extrair sua especificação de movimento, reconstruí-la na stack existente e medir a diferença quadro a quadro, repetindo os ajustes. O diferencial potencial para a nossa fábrica não é adicionar outro renderizador, mas fornecer **engenharia de referência e verificação quantitativa de motion**.

**Hipótese:** uma etapa opcional de análise de referências e comparação visual pode reduzir retrabalho de motion design, melhorar timing/easing e deixar evidências reproduzíveis de qualidade, preservando HyperFrames como executor oficial.

Não assumir que resultados anunciados pelo projeto externo se reproduzem em nosso ambiente; toda afirmação de precisão/performance deve ser verificada por experimento próprio.

## 2. O que o projeto externo oferece (a validar)

Conforme README e `skills/reanimate/SKILL.md` consultados em 03/12/2026:

1. **Captura de referências:** Playwright/Chromium em viewport, gatilho e FPS controlados; inspeção de animações CSS/Web Animations API, estilos e rastreamento de geometria por frame.
2. **Entradas variadas:** URL de página, MP4/MOV/WEBM, GIF, Lottie/Rive ou exportação de protótipo, observadas as limitações de cada formato.
3. **Especificação de movimento:** trigger, início, duração, atraso/stagger, propriedades de origem/destino, easing, transformações e layout.
4. **Comparação mensurável:** capturas idênticas para referência e reprodução, métricas de timing/pixels, folhas lado a lado e relatórios de divergências.
5. **Ciclos iterativos:** corrigir maiores desvios e recapturar, registrando os casos não resolvidos, sem reduzir silenciosamente os critérios.
6. **Recursos avançados sujeitos a validação:** relógio virtual, semente de aleatoriedade e rastreamento Canvas/WebGL/WebGPU/three.js, inclusive shader/uniforms.
7. **Requisitos declarados:** Bun >= 1.1, macOS/Linux; Windows não testado pelo autor. Setup inicial baixa Chromium e FFmpeg estático (aprox. 250 MB segundo README); sem chave de API obrigatória.

Limitações conhecidas declaradas pelo autor: páginas com login, YouTube e Loom exigem gravação fornecida; capturas de GPU/iframes/workers e springs podem ter aproximações ou limites; reproduções de materiais de terceiros exigem atenção a direitos autorais e marcas.

## 3. Sobreposição com a arquitetura existente

| Capacidade | Já presente no Marca Salão | Ganho potencial / questão aberta |
| --- | --- | --- |
| Recriação de vídeo em projeto editável | `.agents/skills/reverse-any-video/` + HyperFrames | Investigar se a captura de **interações de site** e a comparação de elementos trazem dados adicionais; evitar duplicar reversão de vídeo |
| Regras e composição de animação | `.agents/skills/hyperframes-animation/`, `hyperframes-keyframes/` | Reaproveitar spec de timing/easing em composições GSAP seekable; não criar segunda timeline |
| Revisão de movimento | `.agents/skills/motion-quality-reviewer/` | Complementar análise estática com evidência dinâmica comparativa por frame |
| Render e preview | `renderers/hyperframes/`, Video Studio | Permanecem inalterados; Reanimate nunca vira motor de produção |
| Qualidade visual e compliance | Guardrails de marca, workflow de aprovação, VIDEO CLEAN | Métricas são apoio técnico; aprovação humana e regras de marca continuam mandatórias |

**Evitar adoção por redundância:** antes de propor integração, medir quanto do ganho já é obtido por `hyperframes diff`, `measure`, `check`, screenshots, Studio e testes existentes. Caso não exista ganho expressivo, encerrar o estudo como NO-GO.

## 4. Arquitetura-alvo hipotética (sem implementação autorizada)

```text
Referência autorizada (URL, captura, GIF, vídeo ou Lottie)
  -> Sandbox de captura/análise [Reanimate em avaliação]
  -> Spec de movimento neutra + medições + evidências
  -> Mapeamento opcional para receitas existentes HyperFrames/GSAP
  -> Composição HyperFrames sob contratos vigentes
  -> Render/preview da fábrica (sem publicação)
  -> Comparação independente + revisão visual humana
```

**Princípios:** isolamento, fronteiras de entrada/saída documentadas, zero dependência hardcoded de caminhos locais, biblioteca de terceiros não promovida automaticamente a produção, determinismo e logs reproduzíveis. Não tocar `platform/` ou contratos comerciais em um piloto exploratório.

## 5. Plano por fases e critérios de aceite

### F0 — Pesquisa de compatibilidade e segurança (read-only)
- Fixar um commit/tag e verificar licença, conteúdo de `scripts/`, downloads efetuados pelo setup, dependências, superfície de navegador, permissões e estado de manutenção.
- Verificar suporte no ambiente Windows do projeto (preferir Linux/WSL ou sandbox descartável para a POC se necessário).
- Mapear possíveis riscos de coleta em URLs de terceiros, uso de assets, GPU/WebGL, telemetria e exposição de dados.
- **Saída:** matriz `existente / Reanimate / benefício líquido / custo / risco` e GO/NO-GO para piloto.

### F1 — POC externa e descartável
- Usar uma animação **própria ou licenciada**, de escopo pequeno, em ambiente isolado; nenhuma alteração em `main`, `renderers/hyperframes/` ou dependências compartilhadas.
- Capturar referência com viewport, FPS, duração, trigger e recursos fixos; gerar `spec.md`, frames e métricas.
- Repetir captura para verificar estabilidade e medir custo operacional (tempo, CPU/RAM, downloads, ocupação).
- **Saída:** relatório de reprodutibilidade e limitações; sem claims de “pixel-perfect” sem prova.

### F2 — Adaptação mínima à stack existente
- Escolher **um único caso** que não seja coberto de forma equivalente pela skill `reverse-any-video`.
- Descrever um formato neutro de troca: elementos, eventos, tempos, easing, dimensões, fontes/proveniência e tolerâncias.
- Prototipar conversão de spec em **orientação** para receita GSAP HyperFrames; manter timeline única, pausada e seekable.
- **Saída:** proposta de adaptador opcional, testes e rollback; não importar runtime Reanimate no render de produção.

### F3 — Validação visual e critérios quantitativos
- Comparar referência e amostra sob as **mesmas condições** de captura (viewport, crop, FPS, início, fonte, seed e trigger).
- Medir: erro de início/duração (ms), ordem/stagger, família de easing, deslocamento relativo, elementos fora do quadro e diferenças visuais.
- Usar nível `motion-faithful` como padrão; nível `pixel-faithful` somente com assets/fontes/direitos adequados.
- Critério inicial candidato (a validar, não compromisso de produto): timing até ±80 ms em interações suportadas, sem regressões de legibilidade/brand compliance; medir variação entre repetidas capturas antes de definir limite de pixels.
- Registrar ao menos duas execuções repetidas e falhas residuais. Não inferir fidelidade por screenshot isolado.
- **Saída:** evidências verificáveis, revisão humana e recomendação de continuidade.

### F4 — Decisão de produto, somente após v1 homologada
- Proposta GO/NO-GO com esforço, dependências, riscos jurídicos, segurança, benefício, manutenção Windows/Linux e plano de desinstalação.
- Se GO, abrir PR própria, com testes e documentação; **sem habilitar por padrão** até nova aprovação.
- Se NO-GO, preservar apenas aprendizados e referências, sem dependências novas.

## 6. Regras de governança não negociáveis

1. **MKT-VIDEO-003 permanece vigente:** HyperFrames é o motor principal; FFmpeg é infraestrutura e fallback declarado, não concorrência nova.
2. **MKT-VIDEO-002 permanece vigente:** VIDEO CLEAN, export sem áudio e narração separada quando aplicável; não inserir legendas narrativas queimadas por força da skill.
3. Nenhum material externo é publicado, reproduzido comercialmente ou importado sem direito de uso demonstrável. Padrões de movimento podem inspirar criações próprias; código, fontes, modelos, logos e imagens de terceiros não se tornam livres por estarem visíveis.
4. Sem login, cloud render, telemetria, downloads automáticos fora do sandbox, credenciais ou pagamentos sem decisão expressa.
5. Sem autopublicação: aprovação humana, regras de tenant, marca e direitos de mídia continuam prioritárias.
6. Evidências de POC devem usar local controlado e política de retenção definida; não versionar gravações ou assets de terceiros por padrão.
7. Testes atuais de fila, Studio, HyperFrames e workflows não podem regredir.
8. A pesquisa não interfere nas PRs #50 e demais frentes de finalização; qualquer futura implementação começa somente após autorização explícita.

## 7. Tarefas futuras sugeridas

- [ ] Auditar fonte e dependências de Reanimate em SHA fixo.
- [ ] Produzir matriz de redundância frente às skills já instaladas.
- [ ] Selecionar referência própria/autorizada e ambiente descartável.
- [ ] Medir captura, especificação, comparação e estabilidade.
- [ ] Investigar limites do relógio virtual, WebGL e execução Windows.
- [ ] Especificar a eventual interface neutra com HyperFrames, sem segundo motor.
- [ ] Medir benefício contra fluxo atual (`reverse-any-video`/`hyperframes diff`/`motion-quality-reviewer`).
- [ ] Publicar parecer de POC GO / GO COM RESSALVAS / NO-GO.
- [ ] Se aprovado, abrir implementação modular e reversível em PR separada.

## 8. Relação com o roadmap

**Ordem recomendada:** (1) encerrar I-012 e consolidar a PR #50; (2) homologar o fluxo completo v1; (3) retomar este estudo como melhoria futura. A inclusão neste arquivo **não altera** o estado de aprovação de qualquer PR ou entrega.

## 9. Fontes

- [Reanimate — repositório e README](https://github.com/NiazMorshed2007/reanimate)
- [Reanimate — SKILL.md](https://github.com/NiazMorshed2007/reanimate/blob/main/skills/reanimate/SKILL.md)
- [Skill local: reverse-any-video](../../.agents/skills/reverse-any-video/SKILL.md)
- [Skill local: motion-quality-reviewer](../../.agents/skills/motion-quality-reviewer/SKILL.md)
- [Skill local: hyperframes-animation](../../.agents/skills/hyperframes-animation/SKILL.md)
- [Decisão MKT-VIDEO-003](../decisoes/MKT-VIDEO-003-hyperframes-motor-principal.md)

*Documento de planejamento, não declaração de conformidade, instalação ou integração concluída.*
