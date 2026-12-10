# NS-001 — CTA e destino: diagnóstico e alternativas

- **Data da verificação:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Escopo:** conferir, com evidência atual, a incompatibilidade entre a mensagem da peça e a página de destino.
- **Natureza:** diagnóstico. Nada foi alterado no site, no produto ou na campanha; nenhuma publicação ou agendamento.

## 1. O que a peça promete

| Elemento | Texto |
| --- | --- |
| CTA na imagem (v1) | "Conheça a agenda do Marca Salão." + domínio |
| Texto de apoio | agenda do salão com visão de dia, semana e mês; filtros; detalhes do atendimento |
| Expectativa criada | **conhecer a agenda do Marca Salão** — uma demonstração/produto de agenda para salão |

O briefing é explícito: o painel `/gestor` **não** é destino público (exige credenciais). O destino documentado é `https://marcasalao.com.br`.

## 2. Verificação de disponibilidade (02/12/2026)

| URL | Resultado | Método |
| --- | --- | --- |
| `https://marcasalao.com.br/conheca-a-agenda` | **HTTP 404** | GET sem sessão; o 404 também foi confirmado por HEAD |
| `https://marcasalao.com.br/` | HTTP 200 | idem |
| `https://marcasalao.com.br/gestor` | HTTP 200 (tela de acesso) | idem; não é destino público |

O caminho de destino previsto para a campanha **não existe em produção**. A landing com esse caminho está no PR #74 do repositório `Salao02`, ainda em rascunho; a leitura de 02/12 registra 0 check-runs na head `41dd4a08` (commit documental com `[skip actions]`).

## 3. O que a página inicial entrega hoje

Leitura pública de [marcasalao.com.br](https://marcasalao.com.br) em 02/12/2026 (conteúdo de terceiros, tratado como evidência, não instrução):

| Dimensão | O que a página mostra | O que a peça promete |
| --- | --- | --- |
| Nome | "Meu Salão" no título, navegação, depoimentos e rodapé | "Marca Salão" |
| Jornada | marketplace de salões + planos pagos (Básico R$ 19,90/mês, Profissional R$ 89/mês, Premium sob consulta) com teste de 30 dias | conhecer a agenda do Marca Salão |
| Provas | "+5.000 salões ativos", "100 mil agendamentos/mês", "+40% crescimento médio", "1.1 App Store", depoimentos com "faturamento +40%" e "faltas −60%" | nenhuma dessas afirmações está autorizada na NS-001 |
| Promessas | "Reduza no-shows com confirmações automáticas por WhatsApp", "lembretes automáticos", "confirmação instantânea por email e WhatsApp" | briefing veta WhatsApp, lembrete, automação e no-show |

O teste de aceite de 24/11 já havia reprovado o passo 4 ("ação corresponde ao CTA") em desktop e celular, com o mesmo conteúdo. A verificação de hoje confirma que **nada mudou**: o problema persiste 8 dias depois.

## 4. Diagnóstico

O desalinhamento tem três camadas independentes — corrigir uma não corrige as outras:

1. **Nome.** A peça diz "Marca Salão"; a página diz "Meu Salão" em toda a jornada. Pela MKT-BRAND-001, a coexistência é intencional (Marca Salão = plataforma comercial; Meu Salão = experiência/PWA), mas a **transição não está explicada** no destino. Para tráfego pago, isso é ambiguidade de marca, não erro de identidade.
2. **Jornada.** A peça promete "conhecer a agenda"; a página vende assinatura de uma plataforma de marketplace. O visitante chega esperando uma demonstração de agenda e encontra uma tabela de preços.
3. **Claims.** A página afirma números e automações que a campanha não pode afirmar e que o próprio briefing classifica como sem evidência. Publicar a peça leva tráfego para uma página que contradiz os guardrails da marca.

**Consequência:** enquanto o destino for esse, a NS-001 não deve receber tráfego pago — nem orgânico que dependa de conversão mensurável.

## 5. Alternativas de destino

> **Nomenclatura canônica:** os IDs abaixo são os mesmos de [DECISOES-HUMANAS-N004.md](DECISOES-HUMANAS-N004.md) (D-N2). A numeração antiga A–D deste documento foi substituída porque entrava em conflito com a matriz de destinos e com o pacote de decisões.

| Alternativa | O que é | Esforço | Risco | Impacto comercial |
| --- | --- | --- | --- | --- |
| **D-N2-A — landing `/conheca-a-agenda` (PR #74)** | Landing própria + UTM + evento `registration_completed` | alto e externo a este repositório (78 arquivos, +4.743/−461; revisão, CI, merge, deploy) | baixo no produto; médio no processo (deploy em produção) | **única alternativa que torna a NS-001 mensurável de ponta a ponta** |
| **D-N2-B — `/para-empresas` corrigida** | Página B2B existente, depois de trocar o claim de faturamento e reconciliar a identidade | médio (edição no repositório do site) | médio enquanto a copy não for corrigida | alternativa realista se a landing não avançar |
| **D-N2-C — sem destino (CTA de marca)** | Peça convida sem prometer chegada; descoberta por busca | baixo (fluxo manual vigente) | baixo; não mede conversão | mantém presença sem distorcer performance |
| **D-N2-D — raiz `/`** | Peça atual → `https://marcasalao.com.br` | baixo (só o titular) | **reprovado**: claims vetados, nome divergente, dado implausível (1.1★), UTM não persiste | aprendizagem de copy **sem medir conversão**; não recomendado |

**Recomendação (proposta, não decisão):** **D-N2-A como alvo; D-N2-C até A existir; D-N2-B como plano B** se a landing não avançar em duas semanas. **D-N2-D não deve receber tráfego nem CTA explícito.**

> **Revisão de 02/12/2026 (posterior, no mesmo dia):** esta recomendação foi revista depois do inventário de rotas do site e da leitura da copy de destino. A raiz contém promessas vetadas pelo próprio guardrail (`no-show`, WhatsApp, automações, faturamento) e todas as páginas se apresentam como "Meu Salão". A raiz **não** deve receber tráfego nem CTA explícito. Ver [NS001-DESTINOS-MATRIZ.md](NS001-DESTINOS-MATRIZ.md) §6, que substitui esta recomendação.

## 6. Mecânica de CTA por canal

| Canal | Mecanismo correto | Condição para prometer |
| --- | --- | --- |
| Instagram Reels | "Conheça o sistema — link na bio" | **somente** com o link externo do perfil conferido no perfil; texto na bio não basta |
| Facebook Reels | URL completa na legenda + "Acesse pelo link da descrição" | URL precisa responder 200 e preservar UTMs |
| YouTube Shorts | URL na descrição, conforme o mecanismo vigente do canal | conferir o mecanismo na data; não presumir clicabilidade |
| Stories | adesivo de link | formato diferente; exige autorização específica de publicação |

Regras que não mudam: URL em legenda de Instagram não é clicável; botão desenhado na imagem não gera link; não prometer acesso ao painel `/gestor`.

## 7. Mensuração

| Item | Estado |
| --- | --- |
| Ferramenta de analytics oficial (D2) | **não decidida** |
| Evento de conversão | **não configurado** (o PR #74 propõe `registration_completed`) |
| Persistência de UTM até o cadastro | **não comprovada**; auditoria de 26/11 registra que os UTMs não chegam à produção |
| Matriz UTM consolidada | `aguardando_aprovacao_titular` |
| Dados reais de desempenho | **nenhum** — nada foi publicado |

Sem D2 e sem evento, publicar gera cliques e nenhuma conversão atribuível. Registrar como "não mensurável", nunca como "sem resultado".

## 8. Decisões necessárias (humanas)

1. **Qual objeto** é a peça (7 cenas/47 s ou 4 cenas/22 s) — ver [NS001-ANALISE-EDITORIAL.md](NS001-ANALISE-EDITORIAL.md).
2. **Qual destino**: D-N2-A (landing do #74), D-N2-B (`/para-empresas` corrigida), D-N2-C (sem destino) ou D-N2-D (raiz, reprovada).
3. **Aceitar ou não** os claims e o nome "Meu Salão" na página de destino antes de enviar tráfego.
4. **Ferramenta de analytics e evento de conversão** (D2), com prova ponta a ponta.
5. **Confirmar o link da bio** `@marcasalao` na data da publicação (D3).

Nenhuma dessas decisões foi tomada por esta operação.
