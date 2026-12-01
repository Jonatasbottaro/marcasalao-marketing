# MKT-BRAND-001 — Identidades complementares: Marca Salão, Meu Salão e Studio Bella

- **Data:** 26/11/2026
- **Status:** decisão vigente, confirmada expressamente pelo titular
- **Escopo:** comunicação comercial e jornada do produto Marca Salão / Salao02
- **Autoridade:** esclarecimento do titular após a auditoria NS-001 de prontidão comercial
- **Aplicação:** marketing, páginas públicas, onboarding, área autenticada, PWA, campanhas e demonstrações

## Decisão canônica

**Marca Salão** é o nome do projeto/plataforma e da apresentação comercial do site. É a identidade de descoberta: site, divulgação, campanhas, proposta de valor, aquisição e comunicação para potenciais clientes.

**Meu Salão** é a identidade da experiência pessoal de uso: quando um profissional ou gestor adere a um plano, o software passa a representar **o salão dele**. O nome exibido no atalho/app PWA instalado no celular como **“Meu Salão” é intencional**, para transmitir pertencimento. **Não renomear o PWA para Marca Salão.**

**Studio Bella** é o nome de um salão fictício usado na demonstração do produto e na campanha NS-001. Não é nome da plataforma, marca comercial nem cliente real.

As três expressões podem e devem coexistir, respeitando o contexto. **Encontrar “Meu Salão” no aplicativo não é, por si só, erro de marca.**

## Jornada desejada

1. **Descoberta:** o visitante conhece a plataforma **Marca Salão** pelas campanhas/site.
2. **Adesão:** conhece os recursos, seleciona um plano e se cadastra; a comunicação deve explicar a passagem da marca comercial à experiência pessoal.
3. **Uso:** administra o seu negócio na experiência **Meu Salão**.
4. **PWA:** o atalho/app instalado pode exibir **Meu Salão**, por escolha deliberada de produto.

Uma frase de transição pode explicar o conceito, por exemplo: *“Conheça o Marca Salão. Ao começar a usar, você tem seu Meu Salão sempre à mão.”* Isto é **proposta de copy, não texto aprovado para publicação**.

## Regras para agentes e mudanças

- **Não** fazer busca e substituição global de “Meu Salão” por “Marca Salão”.
- **Não** renomear o manifesto, nome/short_name do PWA, ícone/atalho instalado ou títulos internos de uso sem nova aprovação explícita.
- **Não** considerar o contraste entre a campanha **Marca Salão** e o PWA **Meu Salão** um defeito automático.
- **Não** transformar “Studio Bella” em identidade comercial ou expor dados fictícios como depoimentos reais.
- Auditar **por contexto**: comunicação pública de aquisição pode apresentar **Marca Salão**; interface de trabalho pode apresentar **Meu Salão**; demonstração pode exibir **Studio Bella**.
- Se a entrada pública mostrar “Meu Salão”, avaliar **clareza da transição para o visitante**, não impor renomeação. Propor copy explicativa pontual, com revisão humana.
- Dados legais, termos, política de privacidade, titularidade e identificação do prestador devem refletir as informações legais corretas; esta decisão **não** autoriza troca automática de texto jurídico.
- A decisão de marca **não** autoriza merge, deploy, publicação nem alterações de planos/preços.

## Implicações para a NS-001

A auditoria `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md` classificou como B2 a diferença “Marca Salão” × “Meu Salão”. **Retificação:** a coexistência é intencional e não deve bloquear a campanha isoladamente. O controle relevante passa a ser verificar se o visitante entende a transição de marca comercial para experiência “Meu Salão”. Os demais bloqueadores independentes (destino, UTM, mensuração, claims) devem ser avaliados separadamente.

## Fonte da decisão e referências

- Esclarecimento expresso do titular em 26/11/2026.
- Aplicativo: `Jonatasbottaro/Salao02` (documento espelho em `docs/contexto/IDENTIDADES-MARCA-SALAO-MEU-SALAO.md`, na branch de trabalho).
- Campanha: `NS-001` e relatório de prontidão comercial.

> **Errata de referência (01/12/2026, N-001).** O documento espelho
> `docs/contexto/IDENTIDADES-MARCA-SALAO-MEU-SALAO.md` **não existe** na `main`
> (`f07c1c9a`) nem em nenhum dos 47 refs remotos consultados por `git ls-tree`; a menção acima
> era ao estado de uma branch de estação. Enquanto ele não for versionado, **esta decisão é a
> fonte canônica** das identidades Marca Salão / Meu Salão / Studio Bella, complementada pela
> seção de identidade comercial em [../../AGENTS.md](../../AGENTS.md). Nenhuma regra de marca foi
> alterada aqui: os significados, o "não renomear o PWA" e a auditoria por contexto permanecem.

**Registro de intenção de produto; não é comprovação de deploy, configuração de produção ou alteração de código.**
