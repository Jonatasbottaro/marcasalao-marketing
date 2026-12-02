# NS-001 — matriz comparativa de destinos do CTA

- **Data da verificação:** 02/12/2026, requisições GET sem sessão, de estação no Brasil
- **Escopo:** avaliar para onde o CTA da NS-001 pode levar, com critério explícito. Nenhuma página foi alterada.
- **Regra de ouro deste documento:** **HTTP 200 não é aprovação.** Uma página pode responder 200 e contradizer a campanha, o nome da marca e os próprios guardrails.

## 1. Critérios (todos precisam passar)

| # | Critério | Por que |
| --- | --- | --- |
| K1 | **Existe e responde** (GET 200, sem login) | pré-requisito técnico, não mérito |
| K2 | **Mensagem corresponde** à peça: organização/visibilidade da agenda | a promessa da peça precisa continuar verdadeira na chegada |
| K3 | **Identidade coerente**: "Marca Salão" como apresentação comercial | MKT-BRAND-001; "Meu Salão" é a experiência do cliente, não a vitrine |
| K4 | **Copy do destino não viola os guardrails da campanha** | não se envia tráfego para página que promete o que a peça proíbe |
| K5 | **Jornada possível**: o visitante consegue fazer o que o CTA sugere | CTA que não leva a nada é clique perdido |
| K6 | **Mensurável**: UTM preservada e evento de conversão | sem isso não há aprendizagem, só vaidade |
| K7 | **Custo e dependência** para ficar aceitável | quem muda, em qual repositório, com qual prazo |
| K8 | **Reversível**: dá para voltar atrás sem dano | publicar é irreversível; destino deve ser corrigível |

## 2. Inventário real de rotas (02/12/2026)

O site tem 23 URLs no `sitemap.xml`. As relevantes para a campanha:

| Rota | GET | `<title>` |
| --- | --- | --- |
| `/` | 200 | (sem title no HTML servido) |
| `/para-empresas` | 200 | Para Empresas \| Meu Salão |
| `/planos` | 200 | — |
| `/recursos` | 200 | Recursos \| Meu Salão |
| `/sobre` | 200 | Sobre \| Meu Salão |
| `/salons` | 200 | Buscar Salões \| Meu Salão |
| `/salons/studio-bella-demonstracao` | 200 | Studio Bella – Demonstração \| Meu Salão |
| `/avaliacoes` | 200 | Avaliações \| Meu Salão |
| `/gestor` | 200 | tela de acesso (não é destino público) |
| `/conheca-a-agenda` | **404** | — |
| `/precos`, `/cadastro`, `/agenda` | 404 | — |

Duas observações metodológicas:

1. **`HEAD` não é confiável neste servidor.** Várias rotas devolveram erro em `HEAD` e 200 em `GET` na mesma sessão. O teste de destino deve usar `GET`; um "404" obtido por `HEAD` merece confirmação por `GET`. O 404 de `/conheca-a-agenda` foi confirmado nos dois métodos.
2. **Todas as páginas se apresentam como "Meu Salão"**, inclusive a institucional. Não é um deslize de uma página: é a identidade atual do site inteiro.

## 3. O que cada candidato entrega de fato

### A — Raiz `/`

Responde 200, 149 KB. É uma página de marketplace com apelo duplo (cliente final e gestor). Trechos literais:

- "Reduza no-shows com confirmações automáticas por WhatsApp."
- "+40% Crescimento Médio — Aumento no faturamento dos salões"
- "Notificações por e-mail e SMS"
- "5.000+ salões ativos · 100 mil agendamentos/mês · 1.1★ App Store"
- depoimento: "O faturamento aumentou 40% em 3 meses!"
- planos de R$ 19,90 e R$ 89/mês, "30 dias de teste", "Planos pagos após o teste"

Só nesse recorte, a página contém **`no-show`, `whatsapp`, `automáticas`, `sms`, `faturamento`** — cinco famílias de termos que o guardrail da própria campanha veta — e um dado implausível ("1.1★ App Store", repetido como "1.1 Avaliação Média"), que deprecia o produto.

### B — `/conheca-a-agenda` (PR #74, repositório Salao02)

Hoje **404**. É a única rota desenhada para a mensagem da campanha, com UTM e evento `registration_completed` previstos. Não pode ser avaliada em conteúdo porque não existe em produção; a avaliação possível é de intenção e de processo.

### C — `/para-empresas`

Responde 200. É a página B2B do site e a que mais se aproxima da mensagem: fala de "Agenda Inteligente", "Gerencie todos os agendamentos da sua equipe em um só lugar". Mas:

- título e corpo dizem **"Meu Salão"** ("Por que escolher o Meu Salão?");
- abre com **"Aumente seu faturamento"** — promessa vedada;
- oferece **"Pagamento Online … via Stripe"** e **"30 dias de teste"**, que puxam a jornada para contratação antes de o visitante entender a proposta;
- não menciona organização/visibilidade como benefício central; fala de crescimento.

### D — `/salons/studio-bella-demonstracao`

Responde 200 e é o único ponto do site que corresponde ao salão que aparece no vídeo. Porém é uma **página de salão para o cliente final** (agendar um serviço), não uma página de produto. Serve como prova de que a demonstração existe; não serve como destino de CTA de gestão.

### E — `/gestor`

200, mas é tela de login. Enviar tráfego para lá é convidar o visitante a uma parede de credenciais. Já está registrado como proibido prometer acesso ao painel.

### F — Sem destino (CTA de marca)

"Conheça o Marca Salão" sem link, sem "link na bio", sem URL na legenda. Nenhuma jornada prometida; a descoberta acontece por busca. É honesto, mas mede quase nada — e a busca leva ao mesmo site do candidato A.

## 4. Matriz

Legenda: **✔** atende · **~** atende em parte · **✖** não atende

| Critério | A `/` | B `/conheca-a-agenda` | C `/para-empresas` | D `/salons/studio-bella-demonstracao` | E `/gestor` | F sem destino |
| --- | --- | --- | --- | --- | --- | --- |
| K1 existe (GET 200) | ✔ | ✖ (404) | ✔ | ✔ | ✔ | n/a |
| K2 mensagem | ✖ (marketplace) | ✔ (por desenho) | ~ (B2B, foco em crescimento) | ✖ (jornada do cliente) | ✖ | ✔ |
| K3 identidade Marca Salão | ✖ | ✔ (presumido) | ✖ | ✖ | ✖ | ✔ |
| K4 guardrails na copy | ✖ (5 famílias) | ~ (não verificável hoje) | ✖ (faturamento, pagamento) | ~ | ~ | ✔ |
| K5 jornada | ~ (assinar/testar) | ✔ | ~ (teste antes de entender) | ✖ (agendar como cliente) | ✖ (login) | ✖ (nenhuma) |
| K6 mensurável | ✖ | ✔ (previsto) | ~ | ✖ | ✖ | ✖ (só alcance) |
| K7 custo/dependência | alto (outro repositório) | alto (outro repositório + merge + deploy) | médio (editar copy no site) | baixo | baixo | **nenhum** |
| K8 reversível | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| **Veredito** | **reprovado** | **único aprovável, bloqueado** | **reprovado até corrigir copy e identidade** | **prova, não destino** | **não é destino** | **aceitável só como campanha de marca** |

## 5. Conclusão

**Nenhum destino existente está aprovado.** A ordem de proximidade é: **B** (aprovável quando existir) → **C** (aprovável depois de duas correções cirúrgicas) → **F** (aceitável como marca) → **A** (reprovado) → **D/E** (fora de escopo).

As letras A–F são rótulos desta matriz técnica. A decisão canônica usa os IDs de [DECISOES-HUMANAS-N004.md](DECISOES-HUMANAS-N004.md):

| Candidato desta matriz | ID canônico | Veredito |
| --- | --- | --- |
| B — `/conheca-a-agenda` (PR #74) | **D-N2-A** | único aprovável, hoje bloqueado por 404 |
| C — `/para-empresas` | **D-N2-B** | aprovável após corrigir claim e identidade |
| F — sem destino | **D-N2-C** | aceitável como campanha de marca |
| A — raiz `/` | **D-N2-D** | reprovado para tráfego |
| D — `/salons/studio-bella-demonstracao` | — | prova, não destino |
| E — `/gestor` | — | não é destino público |

## 6. Correção da recomendação anterior

O documento [NS001-CTA-E-DESTINO.md](NS001-CTA-E-DESTINO.md) §5 registrou, na primeira versão, "C agora + B como condição para tráfego pago". Com o inventário de rotas e a leitura da copy, essa recomendação **não se sustenta** para a raiz: a página inicial não é apenas "nome divergente", é uma página com promessas vetadas e dados implausíveis. Publicar ali — mesmo organicamente, sem prometer link — cria uma jornada de busca que termina em contradição.

Recomendação revisada:

1. **D-N2-A** (B nesta matriz) é o destino-alvo. Enquanto não existir, a campanha não deve prometer destino.
2. **D-N2-B** (C nesta matriz) é o plano alternativo realista, condicionado a: trocar "Aumente seu faturamento" por benefício verificável, e reconciliar a identidade ("Marca Salão" como vitrine, "Meu Salão" como experiência) — trabalho no repositório do site, fora deste.
3. **D-N2-C** (F nesta matriz) é o modo seguro de publicar a peça **sem** prometer chegada, e deve ser rotulado como campanha de marca, não de conversão.
4. **D-N2-D** (A nesta matriz) não deve receber tráfego pago nem CTA explícito.

## 7. Caminho mínimo para aprovar cada candidato

| Candidato | O que precisa acontecer | Quem faz |
| --- | --- | --- |
| B | merge e deploy do PR #74; conferir `/conheca-a-agenda` 200; conferir UTM e evento | repositório Salao02 |
| C | remover/reformular o claim de faturamento; decidir a identidade da vitrine; conferir se a jornada de teste é a desejada | repositório do site + D-N3 |
| F | escrever CTA sem link e sem "link na bio"; alinhar legenda | editorial (esta branch) |
| A | reescrever a home inteira | fora do escopo desta operação |

## 8. Teste de aceite do destino (reproduzível)

Executar na data da publicação, com o texto final da legenda em mãos:

1. `GET` na URL exata da legenda (não `HEAD`) → **200**.
2. A página contém, visível acima da dobra, a promessa que a peça fez (agenda/organização) → **sim**.
3. A página **não** contém termos vetados pelo guardrail da campanha (busca por whatsapp, sms, automátic*, no-show, faltas, faturamento) → **0 ocorrências**.
4. O nome visível da marca é o que a peça prometeu → **coerente**.
5. A jornada existe e é a prometida (não é login, não é página de salão) → **sim**.
6. Com UTM na URL, o parâmetro sobrevive até o evento → **comprovado**.
7. Registrar: URL, data/hora, resultado de cada item, quem testou.

Qualquer "não" reprova o destino — e a peça continua sem publicação.
