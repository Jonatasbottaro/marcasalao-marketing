# R4 — Fase C: estratégia da primeira campanha comercial candidata

- Data: 05/12/2026 · Base: `<RAIZ>/.workspace/worktrees/r4` @ `6568f5f`
- Insumo: `fase-b-produto-matriz.md` (23 afirmações classificadas) + inventário de mídia real + temas já publicados.

## 1. Direção sugerida × docs reais

A direção "organização e gestão para profissionais e estabelecimentos de beleza" está correta e é a única suportável por evidência: as funcionalidades comprovadas do Marca Salão são de **gestão da agenda** (A1–A10 da matriz B). Nada de automação, notificação, cobrança ou resultados numéricos tem lastro. MKT-BRAND-001 fixa a camada de marca: **Marca Salão** vende, **Meu Salão** é o produto/PWA, **Studio Bella** é o cliente fictício de demonstração.

## 2. Público principal (único)

**Donas e doadores de pequeno/médio salão que exercem a gestão da agenda** — a pessoa que hoje responde por "quem entra, com quem e quando" e que convive com informação distribuída entre caderno, conversa e planilha (A10, tratada como hipótese editorial condicional, nunca estatística).

Excluídos desta peça:
- **Autônomos sem equipe**: a oferta comprovada (filtro por profissional, visão da equipe) não se aplica a quem trabalha sozinho; não há evidência de plano/funcionalidade dedicada a eles.
- **Profissionais da equipe como decisores**: a conta é do salão.
- **Cliente final**: a jornada pública é a NS-002, com briefing e roteiro ainda não aprovados para gravação.

## 3. Dor → benefício → funcionalidade comprovada

| Dor declarada | Benefício prometível | Funcionalidade | Base |
| --- | --- | --- | --- |
| "Não sei como a semana está distribuída entre as pessoas" | Ver a agenda recortada por profissional | Filtro por profissional em `/gestor/agenda` | A4 (comprovada) |
| "Cada lugar mostra um pedaço do dia" | Um só registro, com horário, serviço e status | Agenda do gestor | A1, A7, A9 |
| "Não sei o que já está confirmado" | Status visível do atendimento | Chips de status na agenda | A5, A7 |

## 4. Objetivo comercial (coerente com o estágio)

**Objetivo:** compreensão funcional + tráfego orgânico qualificado para `https://marcasalao.com.br` (200 verificado nesta sessão).

**Não são objetivos desta peça**, porque os destinos necessários ainda não estão funcionais ou decididos:
- captação mensurável — D2 em aberto (sem analytics/UTM ativados; `docs/rastreio-utm.md` exige marcação "NÃO CONFIGURADO");
- tráfego pago — bloqueadores B1 (`/conheca-a-agenda` 404), B3 (UTM não preserva), B4 (sem evento de conversão), conforme `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md`;
- direcionamento a cadastro/plano/checkout — a missão veda encaminhar a destino não verificado como funcional; `/register` responde 200, mas o fluxo de submissão e a concessão real do teste de 30 dias não foram comprovados.

CTA da peça: **"Conheça o Marca Salão"** com a URL da raiz na legenda (Facebook) e chamada neutra no Instagram, porque o link cadastrado na bio não foi conferido (regra de 19/10/2026).

## 5. Três conceitos editoriais internos

| Critério (peso igual) | A · "Um só lugar" | B · "Cada profissional, sua semana" | C · "Confirme sem dúvida" |
| --- | --- | --- | --- |
| Evidência suportada | 5 | 4 | 4 |
| Mídia real limpa disponível | 3 | 4 | 2 |
| Diferenciação frente à NS-001 e aos 17 posts publicados | 1 | 4 | 3 |
| Baixo risco de alegação indevida | 4 | 4 | 3 |
| Força do hook | 3 | 5 | 4 |
| Custo de produção nesta estação | 4 | 5 | 2 |
| **Total** | 20 | **26** | 18 |

- **A · "Um só lugar"** — visões Dia/Semana/Mês do mesmo registro (A1–A3). É literalmente o enredo da NS-001 (roteiro-001 cena 3 e posts de 18/10 e 20/10). Além disso, as capturas limpas existentes só cobrem a visão Semana; Dia e Mês só existem nas capturas E2E de 05/11, que exibem "Meu Salão E2E", "Gestor E2E" e "A pagar" e estão vetadas como frame final.
- **B · "Cada profissional, sua semana"** — recorte da agenda por pessoa (A4) sobre o mesmo registro (A1, A7). Ângulo novo para a marca (a equipe, não a tela) e o único com mídia real aprovada: `CAP-03-v24-filtro.jpg` mostra o filtro "Mariana Silva" ativo com o cabeçalho **"Studio Bella – Demonstração"** já embutido no produto.
- **C · "Confirme sem dúvida"** — transição manual de status (A8). Exige captura do modal, inexistente em versão limpa; e o benefício escorrega facilmente para "não perca clientes", alegação vedada.

## 6. Conceito selecionado — B

**Nome de trabalho:** `camp-r4-marca-salao-agenda-por-profissional-001` (código interno proposto **NS-003**; o registro oficial de campanhas permanece em `tenants/marca-salao/campaigns/` e não é alterado sem autorização).

| Elemento | Definição |
| --- | --- |
| Conceito | A agenda do salão tem um só registro; o recorte por profissional é que dá a visão da equipe. |
| Mensagem principal | Filtre a agenda por profissional e veja horário, serviço e status de cada atendimento dele. |
| Proposta de valor | Clareza sobre a distribuição da semana entre as pessoas do salão, sem planilha paralela. |
| Hook | "Você sabe quantos atendimentos cada profissional tem nesta semana?" (pergunta de reconhecimento, sem garantia de resultado — A9) |
| Demonstração | Tela real do produto: agenda da semana → filtro por profissional (Mariana Silva) → cartões com horário, serviço e status. |
| Fechamento | "Marca Salão — a agenda do seu salão em um só lugar. Conheça o Marca Salão." + URL na legenda. |
| Tom de voz | Claro, prático, profissional; segunda pessoa do plural ("seu salão"); frases curtas; sem jargão de software. |
| Argumentos permitidos | A1, A4, A5, A6, A7, A9, A10 (condicional). |
| Proibidos | preços, planos, Plano Start, teste grátis, notificações/WhatsApp/lembretes/24h/"automático", no-show, redução de faltas, faturamento, "agenda sempre cheia", "5.000+ salões", nota de loja, multi-unidade, UI de pagamento, "Meu Salão" como nome da marca comercial, destinos `/conheca-a-agenda` e `/gestor`. |
| Identidade | Studio Bella exibido como **"Demonstração"** (o rótulo já está na própria interface capturada); sem depoimentos; sem dados reais. |

## 7. Pendências de decisão do titular que a peça não resolve

1. Confirmar o link externo cadastrado no perfil do Instagram antes de qualquer "link na bio".
2. Decidir a landing de campanha (a raiz hoje responde 200 mas exibe a marca do produto, "Meu Salão"); a landing dedicada `/conheca-a-agenda` depende do PR #74 (draft).
3. Ativar ou adiar analytics/UTM (D2).
4. Decidir como tratar "A pagar"/"Pago" e "No-show", elementos reais da interface que estão nos `forbiddenUiElements`/`forbiddenClaims` do tenant — a R4 opta por **recorte editorial** (não mostrar os cartões/chips envolvidos) e registra a contradição, sem alterar a interface nem o guardrail.
5. Aprovar (ou não) a peça como campanha comercial e autorizar publicação — fora do escopo da R4.
