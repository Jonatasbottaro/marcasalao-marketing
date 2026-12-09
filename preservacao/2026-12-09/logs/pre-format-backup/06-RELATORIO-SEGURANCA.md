# 06 — Relatório de segurança (MKT-BACKUP-01)

Data da medição: 09/12/2026. Nenhum valor sensível é impresso neste documento; endereços
e tokens aparecem mascarados ou apenas por comprimento.

## 1. Escopo e método

Quatro superfícies foram varridas, cada uma com evidência em JSON nesta mesma pasta:

| Superfície | Arquivo de evidência | O que foi medido |
|---|---|---|
| 18 refs publicadas (inclui `origin/main`) | `19-AUDITORIA-REFS-PUBLICADAS.json` | 8.489 blobs distintos; 7.331 de texto varridos; 1.158 binários ignorados |
| Árvore da branch de preservação | `06-RELATORIO-SEGURANCA.json` | 5.318 arquivos; 4.377 varridos; 941 ignorados |
| Dados do Studio ainda não publicados | `14-STUDIO-LACUNAS-SEGURANCA.json` | 3.382 arquivos; 2.683 de texto; 699 binários |
| Candidatos do pacote externo | `24-PACOTE-SEGURANCA.json` | 4.710 arquivos; 4.020 de texto; 690 binários |
| E-mails por ref, sem deduplicação | `20-EMAILS-PUBLICADOS.json` | 18 refs medidas isoladamente |

Classes de padrão: token GitHub clássico, chave privada PEM, cabeçalho de autorização,
bearer solto, URL autenticada, atribuição de segredo, e-mail, telefone brasileiro, CPF e
caminho absoluto de estação.

**Correção registrada:** a primeira versão de `20-EMAILS-PUBLICADOS.json` deduplicava blobs
entre refs e atribuía cada arquivo à primeira ref que o continha; isso fez `origin/main`
parecer sem ocorrências. A versão vigente mede cada ref isoladamente e está correta.

## 2. Superfície do repositório

Medido em 09/12/2026 por API:

- Visibilidade: **pública**. Sem forks, sem watchers, tamanho 134.077 KB.
- Branch padrão: `main`.
- Secret scanning: **habilitado**; push protection: **habilitada**.
- Dependabot security updates: **desabilitado**; padrões de segredo não fornecidos pelo
  provedor: **desabilitados**; verificação de validade: **desabilitada**.
- Proteção de `main`: `enforce_admins` ativo, `allow_force_pushes` **falso**,
  `allow_deletions` **falso**; `required_status_checks` **ausente**;
  `required_pull_request_reviews` **ausente**; assinaturas exigidas: falso.
- Rulesets: nenhum. Webhooks: nenhum. Colaboradores: 2.
- Deploy keys: 1, com **permissão de escrita** (título "Hermes vps 02", criada em
  02/10/2026).

Consequência prática: o GitHub **não** bloqueia merge por CI nem por revisão. A disciplina
de gate desta missão é manual e está registrada no relatório final.

## 3. Credenciais, tokens e cabeçalhos

Contagem por padrão nas 18 refs publicadas:

| Padrão | Ocorrências |
|---|---|
| `authorization_header` | 122 |
| `atribuicao_segredo` | 38 |
| `bearer_solto` | 6 |
| `url_autenticada` | 2 |
| `token_github_classico` | 2 |
| `chave_privada` | 1 |

Os três hits de severidade alta foram inspecionados com máscara e são **sintéticos**:

- `chave_privada`: uma única linha marcada como bloco de teste, sem nenhuma linha de
  cabeçalho PEM, em teste de composição do Temporal.
- `token_github_classico` (2): tokens de 25 caracteres dentro de teste que escreve
  `api_key = 'sintetica'`.
- `bearer_solto` e `url_autenticada`: valores curtos de teste e URLs de 101 caracteres em
  `locate.mjs`.

No pacote externo, os 2 hits de token também são sintéticos: um log já sanitizado com valor
de 25 caracteres e o próprio script de varredura, que grava um token de controle de 40
caracteres para provar que o detector funciona. Esse token de controle foi procurado em
345.649 arquivos e aparece **apenas** no script que o cria — nunca foi usado nem transmitido.

**Conclusão: nenhuma credencial real foi encontrada em refs publicadas, em dados do Studio
ou no pacote externo.** Não há, portanto, rotação de credencial exigida por esta missão.

## 4. Dados pessoais — exposição confirmada

O repositório é público e contém endereços de e-mail de terceiros e do titular.

Em `origin/main`: **5 endereços distintos, 14 ocorrências, 9 arquivos**.

| Endereço mascarado | Ocorrências | Arquivos em `origin/main` |
|---|---|---|
| `con****@melhorsalao.com.br` | 5 | `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md`, `docs/auditorias/PIPELINE-OPERACIONAL-E-ALTERNATIVAS-NS-001-N001-2026-12-01.md`, `docs/auditorias/RELATORIO-FINAL-N003-2026-12-02.md` |
| `mul**********@gmail.com` | 4 | `docs/hermes/2026-10-18/BOT-MULTITRACK-HUB.md`, `docs/hermes/2026-10-18/GUIA-COMPLETO.md`, `docs/hermes/2026-10-19/PROMPT-BOT-MULTITRACK-HUB.md` |
| `mar*********@gmail.com` | 3 | `docs/hermes/2026-10-18/BOT-MARCA-SALAO.md`, `docs/hermes/2026-10-18/GUIA-COMPLETO.md`, `docs/hermes/2026-10-19/PROMPT-BOT-MARCA-SALAO.md` |
| `mui**********@gmail.com` | 1 | `docs/hermes/2026-10-18/GUIA-COMPLETO.md` |
| `pro*********@gmail.com` | 1 | `04-legendas/roteiro_demo_link_agendamento.md` |

Nas branches de preservação `backup/pre-format-2026-12-08` e
`backup/studio-restante-2026-12-08`: o endereço do titular (`jon************@gmail.com`)
aparece **500 vezes em 47 arquivos**, em logs de execução do GitHub Actions preservados.
Não aparece em `origin/main`.

Endereços de sistema (`git*@github.com`, `nor****@github.com`) e um endereço interno de
fixture (`rel************@marcasalao.local`) também aparecem; não são dados pessoais.

**Esta exposição é preexistente** — não foi criada por esta missão. Ela exige decisão do
titular.

## 5. Números que parecem dados pessoais mas não são

Os padrões de telefone e CPF atingiram números altos em arquivos de log e de estado:

- Studio não publicado: `telefone_br` 925 e `cpf` 347 em 348 arquivos.
- Árvore de preservação: `telefone_br` 5.292 e `cpf` 5.085 em 784 arquivos.

A classificação contextual mostrou que são identificadores dentro de hashes (839 + 347),
campos numéricos genéricos como `versionId`, `jobId`, `attemptId` e códigos de saída (83), e
timestamps (3). **Nenhum campo suspeito de dado pessoal real foi encontrado** (`campo_suspeito`
= 0). Nenhum e-mail e nenhum token apareceram nessa superfície.

## 6. Caminhos absolutos de estação

Foram medidas 1.957 ocorrências de caminho absoluto desta estação em refs publicadas,
concentradas em 252 arquivos sob `preservacao/`, mais 3 ocorrências em um arquivo do Studio
que estava fora do Git na época da medição.

Isso contraria a regra de portabilidade do `AGENTS.md` para arquivos versionados. É
consequência de preservar logs e patches reais. Classificado como **risco aceito com
opções**, não como bloqueio de formatação.

## 7. Plano de remediação proposto (requer decisão do titular)

1. **E-mails em `origin/main`** — redigir os 9 arquivos em um commit autorizado na `main`.
   Reescrever histórico remoto é proibido nesta missão; o histórico continuará contendo os
   endereços, e apenas o estado atual será limpo.
2. **E-mail do titular em branches de preservação** — opções: tornar as branches de
   preservação privadas, aceitar a exposição, ou redigir os 47 arquivos em um novo commit
   de preservação (o histórico anterior continua acessível).
3. **Deploy key com escrita** — avaliar se ainda é necessária; revogar é decisão do titular
   e não foi feito.
4. **Caminhos absolutos** — opcional; um commit de redação nas branches de preservação
   resolveria o estado atual, não o histórico.
5. **Secret scanning** — considerar habilitar padrões não fornecidos pelo provedor e
   verificação de validade, hoje desabilitados.

Nenhuma dessas ações foi executada: todas alteram conteúdo já publicado ou permissões, o que
está fora da autorização desta missão.

## 8. Limitações

- A ausência de padrões encontrados pelo scanner **não equivale** a garantia absoluta de
  ausência de dados sensíveis.
- Arquivos binários foram ignorados por varredura de conteúdo (1.158 blobs nas refs
  publicadas, 699 no Studio, 690 no pacote).
- Capturas de tela e vídeos não foram inspecionados visualmente nesta auditoria.
- O secret scanning do GitHub cobre padrões de provedores; padrões genéricos estão
  desabilitados, então a cobertura real é a deste scanner.
