# R4.1 Candidato C — Comparação objetiva B × C (Fase O)

- **Data:** 06/12/2026.
- **Candidato B (referência):** MP4 do motor HyperFrames do trabalho R4, 06/12/2026 07:01, `r4-agenda-por-profissional` — composição real do Studio; avaliação preliminar do titular: técnica 9, clareza 8, identidade 7, legibilidade 7, impacto comercial 5, criatividade 5, dinamismo 4. Arquivos de B **não foram alterados** (leitura apenas).
- **Candidato C:** MP4 do Studio desta missão, 06/12/2026 (job `e4b4ed69f44b`).
- **Painel visual:** [comparativo-b-c-painel.png](comparativo-b-c-painel.png) — 5 pares de fotogramas equivalentes (t=2/8/13/18/23 s), coluna esquerda B, coluna direita C.

## 1. Tabela dos 11 critérios

| # | Critério | Candidato B | Candidato C | Melhoria observada |
| --- | --- | --- | --- | --- |
| 1 | Abertura | Título pequeno centrado + sub; 3,1% dos pixels com conteúdo; zero prova de produto (t=2s) | Kicker + título em 3 linhas com highlight amarelo + banda com captura real; 16,2% dos pixels (t=2s) | Prova de produto já no primeiro quadro; hierarquia invertida para título dominante |
| 2 | Identidade visual | Tokens canônicos corretos, aplicação quase só tipográfica | Mesmos tokens (paleta P1, Arimo) com componentes novos derivados do kit: highlight, anéis, pílula, barra; `validate-brand.py` exit 0 | Aplicação mais expressiva sem alterar identidade |
| 3 | Aproveitamento da tela | Bandas vazias grandes: hook ~96% vazio; banda morta entre captura e título na cena 2; endcard vazio abaixo de y1036 | Grade vertical contínua (título → conteúdo → microcopy) em todas as cenas; pós-rebalance sem banda morta central | Formato vertical trabalhado de ponta a ponta |
| 4 | Tamanho das capturas | Captura média (~900 px) sem destaque de região; recortes crus na cena 3 | Capturas ampliadas/reenquadradas por cena com anéis guiando o olhar (Semana, Mariana Silva) | UI legível e atenção dirigida |
| 5 | Legibilidade | Título 56 px e sub 34 px pequenos para 9:16 | Escala 88–100/56/34/28 px; contraste 29/29 pares ≥ AA | Legível em tela de celular sem esforço |
| 6 | Ritmo | Cena 1 byte-idêntica entre 2,5 s e 4,6 s (zero movimento ≥ 2,1 s, md5 do pacote) | 144 tweens, 0 dead zones (animation-map); revelações sequenciais; batida de respiro ~0,7 s entre cenas (medida) | Nenhum trecho estático longo |
| 7 | Motion design | Entradas por fade simples; pouca exploração | Máscaras tipográficas (yPercent 110→0), highlight por clip-path, anéis desenhados, sweep, cards em cascata; somente transform/opacity | Movimento com intenção por elemento |
| 8 | Transições | Cortes secos entre cenas | Clear & enter consistente: saída completa ~0,2 s antes da fronteira, título entrante inicia +0,35 s e completa até +1,0 s (sidecars `appearsBy`) | Continuidade percebida sem falso flicker |
| 9 | Clareza comercial | Aparência de tutorial institucional; mensagens descritivas do app | Narrativa de benefício: pergunta→agenda→busca→status→CTA; uma mensagem por cena | Mensagem de produto, não de funcionalidade |
| 10 | CTA | “Conheça o Marca Salão” + domínio em texto cinza, sem destaque (t=23s) | Barra + “Conheça o” + nome 88 px + pílula amarela com domínio + subline de categoria (t=23s) | CTA identificável de longe; o domínio já existia no B — a melhoria é destaque e escala |
| 11 | Qualidade técnica | h264 Constrained Baseline (level 40), yuv420p, 750 frames, 25,000 s, 0 áudio, 494 kbps (9/10) | h264 Constrained Baseline (level 40), yuv420p, 750 frames, 25,000 s, 0 áudio, 677 kbps; SHA-256 = manifesto; lint 0 erros/0 avisos; check rc 0; motion 6 sidecars/37 asserções; brand rc 0; animation-map 144/144 | Mesma geometria, mesmo perfil e mesmo número de frames — o bitrate maior (+37 %) acompanha o conteúdo adicional por quadro, não um encode pior. Mantido 9/10. |

## 2. Metas qualitativas (avaliação editorial pré-revisão humana)

| Meta | B | C | Nota C | Justificativa com exemplo concreto |
| --- | --- | --- | --- | --- |
| Qualidade técnica: manter ou superar 9/10 | 9 | 9 | **9** — meta atingida | ffprobe h264 1080×1920 30/1, 25,000 s, 750 frames, 0 áudio; SHA = manifesto; todos os gates exit 0 |
| Clareza da mensagem: pelo menos 8/10 | 8 | 9 | **9** — meta superada | Cada cena carrega uma mensagem única com destaque visual que mostra onde olhar (ex.: anel no pill “Semana” na cena 2) |
| Identidade visual: buscar 8/10 | 7 | 8 | **8** — meta atingida | Paleta/tipografia canônicas sem mistura; novos componentes (highlight, anéis, pílula) derivados dos tokens; validate-brand exit 0 |
| Legibilidade: buscar 8/10 | 7 | 8 | **8** — meta atingida | Título do hook em 3 linhas de 76–88 px com máscara; contraste 29/29 AA medido |
| Impacto comercial: buscar 8/10 | 5 | 8 | **8** — meta atingida (proposta) | Hook com prova de produto (16,2% vs 3,1% de pixels de conteúdo), status semântico CONFIRMADO/CONCLUÍDO, CTA com pílula dominante. Nota é proposta editorial; decisão é do titular |
| Criatividade: buscar 8/10 | 5 | 7 | **7** — meta NÃO atingida | Execução sólida de padrões conhecidos (máscaras, anéis, highlight), sem conceito visual novo; declarado honestamente em vez de inflar a nota |
| Dinamismo visual: buscar 8/10 | 4 | 8 | **8** — meta atingida | 144 tweens/0 dead zones vs. hook do B congelado ≥ 2,1 s; toda cena tem movimento ou revelação |

## 3. Métrica objetiva de ocupação (fração de pixels com luma > 60, mesmos tempos)

| Tempo | Cena | B | C | Leitura |
| --- | --- | --- | --- | --- |
| t=2s | 1 hook | 3,1% | 16,2% | C usa o vertical; B quase vazio |
| t=8s | 2 agenda | 33,3% | 35,7% | Ambos com captura; C com destaque por anel |
| t=13s | 3 busca/filtros | 24,8% | 14,8% | B mostra recortes crus (inclusive card com “Cliente não identificado”); C mostra painéis desenhados — brilho maior no B não é qualidade |
| t=18s | 4 status | 2,4% | 14,3% | B em meio a crossfade escuro entre cartões; C mostra os dois cartões semânticos |
| t=23s | 5 CTA | 2,3% | 4,3% | C com pílula + subline; ambos concentrados no centro, C com mais elementos |

## 4. Regressões e limites honestos

- **Regressões encontradas: nenhuma.** Nenhum critério piorou do B para o C; o C mantém o 9/10 técnico.
- **Meta não atingida:** criatividade 7/10 (meta 8) — padrões bem executados, sem conceito novo; declarado em vez de inflado.
- **Nota de impacto comercial é proposta editorial**, não medição; aprovação comercial é registro independente do titular.
- A comparação usa fotogramas estáticos equivalentes + métricas; o vídeo em movimento deve ser revisto pelo titular.
- Arquivos do candidato B (pacote e MP4 em `.workspace/` da worktree r4) permaneceram intocados.
