# MKT-VIDEO-004 — HyperFrames First e modalidades do Video Studio

Data: 08/12/2026. Decisão de produto aprovada pelo titular nesta conversa. Implementação: a reconciliar e homologar. Base documental consultada: main 6568f5fea6ce06ee35d98abaf50d990f2cf5ce27; R4.2 publicada, 50 commits à frente e 0 atrás desta base. Complementa [MKT-VIDEO-003](MKT-VIDEO-003-hyperframes-motor-principal.md), não revoga VIDEO CLEAN.

## Regra permanente
A plataforma não compete com o HyperFrames. Aproveita integralmente as capacidades nativas pertinentes, suportadas e compatíveis, com uma camada fina de integração. Antes de implementar recurso audiovisual, conferir a versão fixada, documentação oficial, skills, CLI/API, integração existente e equivalência técnica. Código próprio exige justificativa de lacuna real de negócio ou integração. Não construir outro editor, timeline, motor de animação/renderização, preview ou catálogo técnico concorrente. Não atualizar dependências automaticamente. Manter FFmpeg para verificação, normalização, legado e fallback explícito.

## Três modalidades aprovadas
1. **Produção guiada:** marca, campanha, objetivo, formato, preset, textos, mídias e CTA; contexto e guardrails aplicados automaticamente; composição parametrizada com recursos nativos.
2. **Criação livre com IA:** briefing em linguagem natural, referências e mídias; agente com contexto de marca utiliza recursos/skills nativos sem ficar restrito a presets comerciais. Aproveitar HF-004 antes de escrever nova implementação. Preservar projeto nativo editável. Se não houver agente conectado, oferecer exportação/importação de briefing e composição claramente identificada, sem simular geração automática.
3. **HyperFrames avançado:** importar/reabrir composições e utilizar editor, preview, componentes, templates, timeline e recursos oficiais pertinentes que a versão realmente suportar. Preferir abrir/integrar editor nativo a duplicá-lo. Qualificar recursos de versões posteriores antes de oferecer.

Os três modos compartilham marca, trabalho, campanha, histórico, validação, fila, revisão e entrega. Não criar três pipelines nem três bancos. Presets comerciais são dados de negócio, não substitutos de templates técnicos.

## Responsabilidades
Manter multi-tenant, brand kits, guardrails, briefing, planejamento de campanha, catálogo de formatos, mídia/proveniência, contexto comercial, presets comerciais, persistência, fila, revisão, aprovação, manifestos e exportação. Delegar composição, animação, edição audiovisual, preview, validação de composição, componentes, timeline e render ao motor quando comprovadamente suportados. Validadores de segurança, formato, mídia, negócio e artefato final permanecem necessários.

## Política e limites
VIDEO CLEAN: vídeo sem áudio, sem legenda narrativa queimada e sem SRT por padrão, narração TXT separada, títulos e CTA gráficos preservados. Legado não é apagado. Gate de tenant/allowlist, integridade, licenças e revisão humana permanecem. Sem cloud, API paga, atualização de runtime, publicação/agendamento ou aprovação comercial automática sem autorização específica. Sem execução de código/composição não confiável fora do isolamento autorizado.

## Critério de descontinuação
Classificar KEEP, DELEGATE, SIMPLIFY, DEPRECATE, LEGACY, UNVERIFIED. Só descontinuar após comprovar equivalência na versão fixada, consumidores, preservação de dados, testes, rollback e autorização para remoção. Não apagar histórico nem retirar proteções. Reutilizar inventários HF-004 e R4.2.

## Aceite de produto
Primeira fatia funcional: marca -> trabalho -> composição nativa existente ou preset autorizado -> preview -> revisão -> render sintético autorizado -> MP4 + TXT + manifesto -> reabrir. Depois, modo criativo e avançado sobre o mesmo fluxo. Medir etapas, intervenção, tempo, consistência e reutilização versus operação direta do HyperFrames. Distinguir requisito aprovado de implementação e homologação.
