# Matriz consolidada de decisões de engenharia de contexto D1–D41

**Projeto:** Marca Salão Marketing. **Data:** 24/12/2026. **Idioma:** português brasileiro.
**Missão:** `MS-ARCH-CONTEXT-2008 / AUD-02.4C`. **Branch:** `experiment/aud-02-4b-context-pilot` (não integrada à `main`).
**Natureza:** registro factual consolidado e recomendações técnicas. **Nenhuma recomendação abaixo constitui aprovação do titular.**

> Fonte primária: tabelas originais de `AUD-02-2-MEMORIA-E-EGM.md` §14 (D1–D11),
> `AUD-02-3-MCPS-SKILLS-E-AGENTES.md` §21.2 (D12–D19),
> `AUD-02-3R-REVISAO-E-INTEGRIDADE.md` §16 (D20–D26),
> `AUD-02-4A-PESQUISA-TECNOLOGICA.md` §24 (D27–D34),
> `AUD-02-4B-PILOTO-E-BENCHMARKS.md` §25 (D35–D38) e
> `AUD-02-4B-R1-CORRECAO-CI.md` §19 (D39–D41).
> Levantamento literal com linhas e perguntas verbatim: `.workspace/logs/aud024c-architecture/decisions-raw.md` (evidência local, fora do Git).

## 1. princípios de consolidação

1. **Preservar identificadores originais** e não reconstruir decisão por suposição.
2. **Não registrar como aprovada** uma recomendação técnica nem uma implementação experimental.
3. **Agrupar equivalentes**: 41 identificadores correspondem a **20 itens consolidados**, dos quais **17 exigem decisão ativa do titular** e 3 são ratificações de execução já comprovada.
4. **Separar fatos verificados** (Git/código/execução) de recomendações e de dependências externas.
5. **Não confundir namespaces homônimos**: `D1–D3` de `docs/checklist-decisoes-titular.md` (identidade visual/UTMs), `D1–D8` de `AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001` e `D1–D5` de I-015/I-016 não integram esta série.

### Classificações utilizadas

`RESOLVIDA_POR_EVIDENCIA` · `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` · `RECOMENDACAO_TECNICA` · `DECISAO_DO_TITULAR` · `ADIADA` · `SUPERADA` · `DEPENDENTE_DE_EXPERIMENTO` · `DEPENDENTE_DE_AUTORIZACAO` · `INCONCLUSIVA`.

## 2. Matriz completa D1–D41

| ID | Origem | Pergunta original (resumo fiel) | Classificação | Grupo | Estado factual (24/12/2026) |
| --- | --- | --- | --- | --- | --- |
| D1 | AUD-02.2 §14 | Destino da PR #1 | `DECISAO_DO_TITULAR` | G01 | Preservada como histórica, não mesclada; sem deliberação formal |
| D2 | AUD-02.2 §14 | Instalar AI Memory nesta estação | `DECISAO_DO_TITULAR` | G02 | Não instalada; marker inerte |
| D3 | AUD-02.2 §14 | Identidade canônica do projeto | `DECISAO_DO_TITULAR` | G03 | `.ai-memory.toml` mantém `project="marcasalao"` |
| D4 | AUD-02.2 §14 | Marker por marca | `ADIADA` | G02 | Não criado; depende de D2/D3 |
| D5 | AUD-02.2 §14 | Perfil `central-marketing-marcasalao` | `DEPENDENTE_DE_AUTORIZACAO` | G02 | Inerte, sem perfil provisionado |
| D6 | AUD-02.2 §14 | Embeddings e LLM | `RECOMENDACAO_TECNICA` | G04 | Nenhum embedding/LLM ativo; `none` recomendado |
| D7 | AUD-02.2 §14 | Retenção/captura | `RECOMENDACAO_TECNICA` | G02 | Captura automática desativada; `capture_assistant=false` recomendado |
| D8 | AUD-02.2 §14 | EGM: manter/atualizar | `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` | G05 | Bundle `0.1.1`/`70406c4d` versionado e íntegro; sem v0.2.0 |
| D9 | AUD-02.2 §14 | EGM no Antigravity | `INCONCLUSIVA` | G05 | Plugin `unmatched` divergente; consequência operacional inconclusiva |
| D10 | AUD-02.2 §14 | Acesso para criar PR Draft | `DEPENDENTE_DE_AUTORIZACAO` | G06 | Sem cliente autenticado; PRs não criadas |
| D11 | AUD-02.2 §14 | Escopo da próxima auditoria | `SUPERADA` | G07 | AUD-02.3/02.3R/02.4A/02.4B/02.4B-R1 executadas; cadeia segue em D41 |
| D12 | AUD-02.3 §21.2 | Priorizar achados `CTX-TOOLS` | `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` | G08 | 001/011/012 tratados na AUD-02.3R; demais registrados |
| D13 | AUD-02.3 §21.2 | Cânone do `skills-lock.json` | `RESOLVIDA_POR_EVIDENCIA` | G08 | Algoritmo `vercel-labs/skills` documentado; verificação 9/9 MATCH |
| D14 | AUD-02.3 §21.2 | Bundle EGM do Antigravity | `SUPERADA` | G05 | Investigação documental concluída em AUD-02.3R §8; desdobrada em D22 |
| D15 | AUD-02.3 §21.2 | Permissões Postiz por canal | `DECISAO_DO_TITULAR` | G09 | Risco externo RR6/R3 aberto; fora deste repositório |
| D16 | AUD-02.3 §21.2 | Trusts das IDEs | `DECISAO_DO_TITULAR` | G10 | Nenhum trust alterado; equivalente a D24 |
| D17 | AUD-02.3 §21.2 | Registro do MCP do Studio por IDE | `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` | G11 | Documentado em `tools/produce/README.md`; sem auto-registro |
| D18 | AUD-02.3 §21.2 | Acesso para PR Draft ("Mesmo D10") | `DEPENDENTE_DE_AUTORIZACAO` | G06 | Duplicação literal de D10 |
| D19 | AUD-02.3 §21.2 | Escopo AUD-02.4 | `SUPERADA` | G07 | Reformulada em D26 e executada por autorizações próprias |
| D20 | AUD-02.3R §16 | Lock de skills | `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` | G08 | Lock mantido, 9/9 íntegro; sem regeneração/remoção |
| D21 | AUD-02.3R §16 | Procedência das 22 skills fora do lock | `DEPENDENTE_DE_AUTORIZACAO` | G08 | Classificação concluída na AUD-02.4C (6/14/2); nenhum pin/remoção |
| D22 | AUD-02.3R §16 | Plugin EGM do Antigravity | `DECISAO_DO_TITULAR` | G05 | Sem evidência de uso; sem alteração |
| D23 | AUD-02.3R §16 | Autenticação GitHub | `DEPENDENTE_DE_AUTORIZACAO` | G06 | Reedição de D10/D18; sem cliente no agente |
| D24 | AUD-02.3R §16 | Trusts e configurações de IDE | `DECISAO_DO_TITULAR` | G10 | Equivalente a D16 |
| D25 | AUD-02.3R §16 | `.agents/**` EOL | `ADIADA` | G08 | Nenhuma regra `eol=lf` aplicada; diferença documentada pendente |
| D26 | AUD-02.3R §16 | Escopo AUD-02.4 | `SUPERADA` | G07 | Reedição de D19; sucedida por D34/D38/D41 |
| D27 | AUD-02.4A §24 | Autorizar piloto CEN-B-24A | `RESOLVIDA_POR_EVIDENCIA` | G12 | Piloto executado e medido na AUD-02.4B; CI verde em `ad1fa123` |
| D28 | AUD-02.4A §24 | Adotar memória local | `RECOMENDACAO_TECNICA` | G02 | Não adotada; necessidade não demonstrada |
| D29 | AUD-02.4A §24 | Destino das 22 skills fora do lock | `DEPENDENTE_DE_AUTORIZACAO` | G08 | Equivalente a D21 |
| D30 | AUD-02.4A §24 | Autenticação GitHub | `DEPENDENTE_DE_AUTORIZACAO` | G06 | Quarta reedição de D10 → D18 → D23 → D30 |
| D31 | AUD-02.4A §24 | Banco vetorial/embeddings | `RECOMENDACAO_TECNICA` | G04 | Não adotado; nenhum problema semântico demonstrado |
| D32 | AUD-02.4A §24 | Framework de orquestração | `RECOMENDACAO_TECNICA` | G13 | Não adotado |
| D33 | AUD-02.4A §24 | Interface de documentação | `RECOMENDACAO_TECNICA` | G14 | Git + Markdown; sem site/vault versionado |
| D34 | AUD-02.4A §24 | Escopo AUD-02.4B | `RESOLVIDA_POR_EVIDENCIA` | G07 | Piloto executado e encerrado em 23/12/2026 |
| D35 | AUD-02.4B §25 | Manter ou remover ambiente experimental | `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` | G15 | Ambiente preservado conforme orientação do titular |
| D36 | AUD-02.4B §25 | Adotar FTS5 como busca permanente | `RECOMENDACAO_TECNICA` | G16 | Sob demanda, com melhoria medida na AUD-02.4C; aguarda titular |
| D37 | AUD-02.4B §25 | Adotar Serena como MCP opcional | `RECOMENDACAO_TECNICA` | G17 | Instalado só no experimental; sem ativação permanente |
| D38 | AUD-02.4B §25 | Escopo AUD-02.4C | `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` | G18 | Executado na branch experimental; proposta aguarda aprovação |
| D39 | AUD-02.4B-R1 §19 | `failureDetails` como contrato aditivo | `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` | G19 | Implementado e testado; ausente na `main` |
| D40 | AUD-02.4B-R1 §19 | Build local da platform pré-requisito | `RECOMENDACAO_TECNICA` | G20 | Documentado como pré-requisito das suítes amplas nesta proposta |
| D41 | AUD-02.4B-R1 §19 | Escopo AUD-02.4C após correção | `IMPLEMENTADA_AGUARDANDO_RATIFICACAO` | G18 | CI verde confirmado; entrega documental na branch experimental |

## 3. Decisões consolidadas (20 itens)

Os 41 identificadores se reduzem a 20 itens independentes (17 decisões ativas + 3 ratificações). Cada recomendação declara benefício, risco, custo, alternativa, consequência de não adotar e critério futuro de aceite. **Todas permanecem sem ratificação formal do titular.**

| Grupo | IDs consolidados | Pergunta única | Recomendação técnica (não aprovada) |
| --- | --- | --- | --- |
| G01 | D1 | Destino da PR #1 | Manter como histórica, sem merge; recuperação seletiva apenas em nova branch após D2 |
| G02 | D2, D4, D5, D7, D28 | AI Memory, markers, perfil de servidor e captura | Não instalar agora; se aprovado no futuro, piloto local com `data_dir` na raiz, `capture_assistant=false`, sem perfil remoto não provisionado |
| G03 | D3 | Identidade canônica | Manter `project="marcasalao"` até deliberação explícita sobre `marcasalao-marketing` |
| G04 | D6, D31 | Embeddings, LLM e banco vetorial | Manter `embedding_provider="none"` e sem banco vetorial; FTS5 + grep cobrem a necessidade medida |
| G05 | D8, D9, D14, D22 | EGM versionado e plugin do Antigravity | Manter bundle 0.1.1 íntegro; não atualizar nem reinstalar plugin `unmatched` sem evidência de uso e decisão |
| G06 | D10, D18, D23, D30 | Via autenticada para PR Draft e CI | Regularizar **uma** via por estação (CLI autenticado ou conector autorizado), sem expor token; manter branches e push como fallback |
| G07 | D11, D19, D26, D34 | Sequência e escopo das auditorias | Registrar cadeia executada (02.3 → 02.4A/4B/4B-R1 → 02.4C); não iniciar 02.5/03 sem pedido |
| G08 | D12, D13, D20, D21, D25, D29 | Lock e procedência das skills | Manter lock 9/9 íntegro; adotar classificação AUD-02.4C (6 próprias / 14 HyperFrames / 2 vendored); pinar ou remover só com decisão; documentar EOL |
| G09 | D15 | Permissões Postiz por canal | Missão própria no Servidor02 (fora deste checkout); risco RR6 permanece aberto |
| G10 | D16, D24 | Trusts e configurações das IDEs | Manter até revisão do titular; nenhum trust alterado por agente |
| G11 | D17 | Registro do MCP do Studio | Manter documentação sob demanda em `tools/produce/README.md`; sem registro automático em IDE |
| G12 | D27 | Piloto CEN-B-24A | Executado e medido; ratificar encerramento e preservação do ambiente (G15) |
| G13 | D32 | Framework de múltiplos agentes | Não adotar; subagentes nativos e Git + docs resolvem o fluxo atual |
| G14 | D33 | Interface de documentação | Manter Git + Markdown; Obsidian opcional apontando para o checkout; sem site |
| G15 | D35 | Ambiente experimental | Manter para reprodução até decisão de arquivamento |
| G16 | D36 | Índice FTS5 | Adotar **sob demanda**, com `retrieval.py` e script versionado, nunca como fonte oficial |
| G17 | D37 | Serena | Manter opcional por projeto, modo leitura, consulta progressiva; não requisito de inicialização |
| G18 | D38, D41 | Aprovação da arquitetura AUD-02.4C | Aprovar (ou rejeitar) a proposta em `CTX-ADR-001-ENGENHARIA-CONTEXTO.md`; não autoriza integração automática |
| G19 | D39 | `failureDetails` no runner | Ratificar como contrato aditivo padrão (compatibilidade preservada) |
| G20 | D40 | Build da platform pré-requisito | Documentar build local para suítes amplas; não exigir build para testes puros |

> Nota de contagem: G12 (piloto), G19 (`failureDetails`) e G20 (pré-requisito de build) são ratificações de trabalho já executado/documentado; os demais 17 itens exigem deliberação do titular.

## 4. Detalhamento das recomendações (benefício / risco / custo / alternativa / não adotar / aceite)

### G01 — PR #1 (D1)
- **Benefício:** preserva histórico sem arrastar 918 commits e seed incompatível com VIDEO CLEAN.
- **Risco:** perda de ideias úteis se não houver recuperação seletiva documentada.
- **Custo:** zero para manter aberta/Draft; baixo para auditar seletivamente.
- **Alternativa:** fechar ou recuperar 16 arquivos `REUTILIZAVEL_COM_ADAPTACAO` em nova branch.
- **Consequência de não adotar:** risco de merge acidental de `video-sem-audio.md` contra MKT-VIDEO-002.
- **Critério de aceite:** PR #1 permanece não mesclada; qualquer recuperação nasce de nova proposta com SHA e validação.

### G02 — AI Memory (D2, D4, D5, D7, D28)
- **Benefício:** evita infraestrutura e captura automática não comprovadas.
- **Risco:** continuidade dependerá sempre de Git + documentação; dor real pode reaparecer.
- **Custo:** zero imediato; reavaliação futura exige piloto local.
- **Alternativa:** piloto B local com `data_dir` em `<RAIZ>/.workspace/`, `capture_assistant=false`, `embedding_provider=none`, sem perfil remoto.
- **Consequência de não adotar:** nenhuma instalação; nenhuma captura de conversa.
- **Critério de aceite:** demonstração de necessidade com recuperação insuficiente por Git+FTS5 + aprovação explícita + verificação de isolamento.

### G03 — Identidade canônica (D3)
- **Benefício:** estabilidade do marker já configurado (`workspace="marketing"`, `project="marcasalao"`).
- **Risco:** divergência semântica com o nome do repositório `marcasalao-marketing`.
- **Custo:** nenhum; documentação de nomenclatura.
- **Alternativa:** migrar para `marcasalao-marketing` em documents e futures configurações.
- **Consequência de não adotar:** ambiguidade persistente entre projeto e repositório.
- **Critério de aceite:** decisão escrita do titular e atualização coordenada de `AGENTS.md`/`.ai-memory.toml`.

### G04 — Embeddings e vetores (D6, D31)
- **Benefício:** sem downloads de modelos, sem dependência de provedor, sem dados enviados fora.
- **Risco:** consultas puramente semânticas continuam sem suporte.
- **Custo:** índice FTS5 sob demanda (~10 MB) + grep.
- **Alternativa:** sqlite-vec local após demonstração de lacuna semântica em PT-BR.
- **Consequência de não adotar:** nenhuma mudança funcional; recursão para busca lexical + continuidade determinística.
- **Critério de aceite:** evidência de falha de recall semântico em corpus congelado, com avaliação de custo/licença.

### G05 — EGM (D8, D9, D14, D22)
- **Benefício:** bundle versionado íntegro e verificável offline (`verify_egm_install.py`).
- **Risco:** plugin instalado divergente (`unmatched`, 92 arquivos) sem consequência operacional comprovada.
- **Custo:** manutenção do bundle versionado; nenhuma alteração de IDE.
- **Alternativa:** investigar empacotamento do plugin ou remover com autorização.
- **Consequência de não adotar:** divergência local permanece documentada como pendência P4.
- **Critério de aceite:** decisão do titular com evidência de uso no Antigravity ou autorização de remoção.

### G06 — Autenticação GitHub (D10, D18, D23, D30)
- **Benefício:** destrava PR Draft e consulta autenticada de CI sem expor credenciais.
- **Risco:** instalação de CLI ou conector amplia superfície de acesso; token mal guardado.
- **Custo:** uma configuração por estação, fora do Git.
- **Alternativa:** manter branches + push e revisão pelo titular (estado atual).
- **Consequência de não adotar:** PRs A/B permanecem bloqueadas; CI monitorado só por evento `push`.
- **Critério de aceite:** `gh auth status` ou conector autorizado funcional sem credencial versionada; PR Draft criada sem alteração de proteções.

### G07 — Cadeia de auditorias (D11, D19, D26, D34)
- **Benefício:** evita reabrir escopos já executados.
- **Risco:** próxima etapa sem definição permanece proposta.
- **Custo:** nenhum.
- **Alternativa:** iniciar AUD-02.5/03 sem autorização (não permitido).
- **Consequência de não adotar:** pendências de governança seguem registradas.
- **Critério de aceite:** novo pedido explícito do titular delimita a próxima missão.

### G08 — Skills e lock (D12, D13, D20, D21, D25, D29)
- **Benefício:** integridade reproduzível das 9 entradas do lock; procedência conhecida das 22 restantes.
- **Risco:** 14 skills HyperFrames compartilham mecanismo de atualização externo; ausência de pin individual.
- **Custo:** revisão de inventário (concluída); nenhuma modificação de skill.
- **Alternativa:** pinar as 22 ou remover duplicadas/obsoletas mediante autorização.
- **Consequência de não adotar:** risco RR4 permanece aberto.
- **Critério de aceite:** decisão do titular sobre pin/consolidação; documentação de EOL `.agents/**` se mantido.

### G09 — Postiz por canal (D15)
- **Benefício:** mantém risco externo isolado do repositório de engenharia de contexto.
- **Risco:** 4 canais compartilham organização/chave sem barreira por canal (RR6, severidade Alta).
- **Custo:** missão dedicada no Servidor02.
- **Alternativa:** manter sem alteração (atual).
- **Consequência de não adotar:** risco operacional externo permanece.
- **Critério de aceite:** revisão de permissões no Servidor02 com evidência de isolamento por canal.

### G10 — Trusts das IDEs (D16, D24)
- **Benefício:** nenhuma alteração de configuração privada sem consentimento.
- **Risco:** trusts assimétricos (Codex sem repo confiado; Antigravity com `system32`) e `mcp_config.json` global inválido.
- **Custo:** revisão manual do titular.
- **Alternativa:** corrigir trusts por decisão do titular.
- **Consequência de não adotar:** RR7 aberto; nenhuma mudança pela IA.
- **Critério de aceite:** confirmação explícita de quais entradas manter/corrigir.

### G11 — MCP do Studio (D17)
- **Benefício:** documentação clara de uso sob demanda, permissões e isolamento de instâncias.
- **Risco:** registro automático em IDE poderia ativar servidor indevidamente.
- **Custo:** zero adicional (documentação já entregue).
- **Alternativa:** registrar MCP permanentemente em uma IDE.
- **Consequência de não adotar:** configuração manual porIDE quando necessário.
- **Critério de aceite:** documento `tools/produce/README.md` permanece atualizado; nenhum auto-registro.

### G12 — Piloto CEN-B-24A (D27)
- **Benefício:** evidência medida de que FTS5 + grep e Serena são úteis com ressalvas, sem instalar memória/vetores.
- **Risco:** amostra pequena (5 repetições A/B, 3 C), uma estação.
- **Custo:** ambiente confinado em `.workspace/tools/aud024b-pilot/` (~centenas de MB).
- **Alternativa:** descartar piloto e manter apenas Git + docs.
- **Consequência de não adotar:** perda de reprodutibilidade.
- **Critério de aceite:** CI verde em `ad1fa123`, evidências locais preservadas, titular ratifica encerramento.

### G13 — Framework de orquestração (D32)
- **Benefício:** evita dependência e modelo mental novos sem problema comprovado.
- **Risco:** fluxos complexos futuros podem exigir estado durável.
- **Custo:** zero.
- **Alternativa:** LangGraph/CrewAI apenas se fluxo recorrente exigir.
- **Consequência de não adotar:** orquestração permanece documental + subagentes nativos.
- **Critério de aceite:** evidência de fluxo automatizado recorrente que Git + docs não sustentam.

### G14 — Interface documental (D33)
- **Benefício:** Markdown versionado permanece legível em qualquer IDE, sem sincronização paralela.
- **Risco:** navegação menos visual que wiki/Obsidian.
- **Custo:** zero; Obsidian opcional aponta para o checkout.
- **Alternativa:** site publicado ou cofre externo (rejeitado pela regra de armazenamento na raiz).
- **Consequência de não adotar:** nenhuma.
- **Critério de aceite:** nenhum documento duplicado fora do repositório.

### G15 — Ambiente experimental (D35)
- **Benefício:** reprodução dos benchmarks e do tokenizer local sem downloads.
- **Risco:** centenas de MB em `.workspace/` por estação.
- **Custo:** espaço em disco (D:), sem impacto no Git.
- **Alternativa:** remoção mediante autorização expressa.
- **Consequência de não adotar:** perda de evidência local; reconstrução exige novo ambiente.
- **Critério de aceite:** titular decide manter ou arquivar; remoção nunca sem autorização.

### G16 — FTS5 sob demanda (D36)
- **Benefício:** recall mediano 1,000 contra 0,500 antes, no mesmo corpus, com saída estruturada e explicável.
- **Risco:** latência ~150 ms por consulta no modo completo; índice precisa ser reconstruído ao trocar SHA; não resolve código nem JSON.
- **Custo:** ~10 MB de índice + script Python padrão (sem dependências).
- **Alternativa:** adotar como índice permanente integrado à IDE (não recomendado) ou manter somente grep.
- **Consequência de não adotar:** perda do ganho de recall em consultas documentais longas e críticas B05/B08/B11.
- **Critério de aceite:** titular aprova uso sob demanda; validação docs/runner verdes em CI.

### G17 — Serena opcional (D37)
- **Benefício:** melhor precisão/F1 para código (0,625/0,702 no piloto), símbolos e impacto de alteração.
- **Risco:** exige Python 3.13 confinado, ~125 MB de cache LSP, segundos por chamada e busca genérica ruidosa (B04: 141.786 chars).
- **Custo:** instalação local por estação + consulta progressiva obrigatória.
- **Alternativa:** não instalar e usar `git grep`/ripgrep + leitura direta.
- **Consequência de não adotar:** análise de impacto de refatoração mais manual.
- **Critério de aceite:** piloto em uma IDE por vez, modo leitura, limites explícitos, nenhuma escrita na worktree.

### G18 — Proposta arquitetural (D38, D41)
- **Benefício:** consolida 9 auditorias em uma arquitetura mínima, IDE-agnóstica e degradável.
- **Risco:** adoção precipitada de componentes experimentais sem necessidade comprovada.
- **Custo:** documentação e validação; nenhuma mudança de produção.
- **Alternativa:** rejeitar a proposta e manter regime documental atual.
- **Consequência de não adotar:** decisões D1–D41 seguem dispersas em 6 relatórios.
- **Critério de aceite:** aprovação explícita do titular em `CTX-ADR-001-ENGENHARIA-CONTEXTO.md`; após aprovação, planejar integração controlada em missão própria.

### G19 — `failureDetails` (D39)
- **Benefício:** diagnóstico imediato de `_FailedTest` e erro de importação no CI, com sanitização.
- **Risco:** vazamento se sanitização falhar ou payload crescer (limitado a 10 detalhes, mensagem ≤300, traceback ≤1200).
- **Custo:** aditivo, compatível com contratos anteriores; coberto por DIAG-01…DIAG-10.
- **Alternativa:** manter somente `failureNames`.
- **Consequência de não adotar:** próxima falha de importação exigirá consulta de logs autenticados.
- **Critério de aceite:** ratificação e integração controlada do contrato aditivo.

### G20 — Build da platform (D40)
- **Benefício:** diagnóstico claro de pré-requisito para suítes amplas locais (`--smoke`/`--fast`), sem build obrigatório para testes puros.
- **Risco:** confundir "teste puro" com "teste que depende da ponte compilada".
- **Custo:** documentação em `docs/governanca/CI-E-PRS.md` e no relatório central.
- **Alternativa:** exigir build para toda suíte (rejeitado: penaliza testes unitários).
- **Consequência de não adotar:** falhas locais repetidas por ausência de `platform/dist`.
- **Critério de aceite:** documentação classifica cada suíte e o comando oficial de build; nenhum teste removido ou marcado skip para ocultar falha.

## 5. Limites desta matriz

- Nenhuma deliberação formal do titular sobre D1–D41 foi localizada nos documentos vigentes; a classificação `DECISAO_DO_TITULAR` identifica temas que **exigem** decisão, não decisão já tomada.
- `RESOLVIDA_POR_EVIDENCIA` significa fato comprovado por evidência local/Git, não aprovação de arquitetura.
- A aprovação da arquitetura proposta (G18) é pré-requisito para integrar o piloto à `main`; esta missão não realiza merge.

MS-ARCH-CONTEXT-2008 — MATRIZ D1–D41 CONSOLIDADA
