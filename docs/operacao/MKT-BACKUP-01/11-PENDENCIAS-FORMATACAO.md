# 11 — Pendências para a formatação (MKT-BACKUP-01)

Data: 09/12/2026. Este documento lista o que ainda impede o veredito
"GO — PRONTO PARA FORMATAÇÃO" e responde às 15 perguntas de auditoria de perda.

## 1. Bloqueios

### 1.1 O pacote externo ainda está neste computador

- Caminho: `<RAIZ>/.workspace/archives/pacote-externo-2026-12-09`
- 4.805 arquivos, 437.680.347 bytes
- SHA-256 do manifesto `PACOTE.sha256`: `b08f4068b9aa7c56c4e7678f98715722aa9f3be060b3fcdb60059d3fbff60c83`

Não existe HD externo, NAS ou destino autorizado nesta estação. Enquanto o pacote não for
copiado e o hash conferido no destino, **todo esse material existe apenas no disco que será
formatado**.

### 1.2 Material essencial que só existe no pacote

- Entregas e pacotes de revisão de campanhas (incluindo NS-001) em `tmp-essencial/`:
  3.715 arquivos, 222.256.768 bytes.
- Logs não publicados em `logs-nao-publicados/`: 947 arquivos, 59.189.580 bytes.
- Os 7 originais com fim de linha misto em `originais-cr/`, que nenhum checkout reproduz.
- Os dois bundles, incluindo o bundle base de 117.120.269 bytes.

## 2. Decisões que pertencem ao titular

| Item | Fato medido | Opções |
|---|---|---|
| E-mails de terceiros em `origin/main` | 5 endereços, 14 ocorrências, 9 arquivos | Redigir em commit autorizado na `main`; o histórico manterá os endereços |
| E-mail do titular em branches de preservação | 500 ocorrências em 47 arquivos, em 2 branches públicas | Tornar as branches privadas, aceitar, ou redigir em novo commit |
| Deploy key com escrita | 1 chave ("Hermes vps 02", criada em 02/10/2026) | Avaliar necessidade; revogar é decisão do titular |
| Caminhos absolutos de estação | 1.957 ocorrências em refs publicadas (252 arquivos em `preservacao/`) | Aceitar, redigir o estado atual, ou tornar as branches privadas |
| Secret scanning do GitHub | Padrões não fornecidos pelo provedor e verificação de validade desabilitados | Habilitar |
| PRs com CI vermelho | #34 (0 aprovados / 10 falhas) e #35 (0 aprovados / 4 falhas) | Corrigir em missão própria; estão preservados |
| PRs em rascunho | #58, #59, #51, #45, #44, #43, #31, #1 | Homologar em missão própria; estão preservados |

Nenhuma dessas ações foi executada: todas alteram conteúdo já publicado ou permissões.

## 3. Pendências desta missão

1. Merge da PR #61 (`docs/restauracao-pos-formatacao-2026-12-08`) assim que o último check
   de render real concluir, e confirmação do SHA da `main`.
2. Atualização dos documentos canônicos com os números finais, commit, push e PR própria.
3. Segundo bundle complementar cobrindo o commit final, sem apagar os anteriores.
4. Limpeza das worktrees e clones auxiliares criados por esta missão.

## 4. Auditoria de perda — 15 perguntas

| # | Pergunta | Resposta | Base |
|---|---|---|---|
| 1 | Commit relevante só local? | **Não** | 6 branches só locais, todas contidas em refs publicadas; 29 commits pendurados classificados; 17 blobs pendurados preservados |
| 2 | Branch só local? | **Não** | As 6 branches locais sem remoto estão contidas em refs publicadas (`git branch -r --contains`) |
| 3 | Worktree não preservada? | **Não** | 7 worktrees sujas, 98 de 98 arquivos preservados por identidade de blob |
| 4 | Stash sem backup? | **Não** | Stashes inventariados; os blobs exclusivos de stash foram para a branch de preservação |
| 5 | Patch sem backup? | **Não** | Patches em `preservacao/` e no pacote externo |
| 6 | Código permanente só em `.workspace`? | **Não** | Publicado em branches `backup/*` |
| 7 | Documentação importante só local? | **Parcial** | Os relatórios desta missão estão em `.workspace/logs/pre-format-backup/`; a publicação em branch remota está no item 3.2 |
| 8 | Composição nativa sem preservação? | **Não** | `backup/pre-format-2026-12-08` e `backup/studio-restante-2026-12-08` |
| 9 | Mídia importante sem preservação? | **Parcial** | Mídia de campanha está no pacote, não no GitHub; depende do item 1.1 |
| 10 | Trabalho do Studio sem backup? | **Não** | 6.227 de 6.227 entradas conferidas byte a byte no clone |
| 11 | Objeto LFS necessário indisponível? | **Não aplicável** | 0 ponteiros LFS no repositório |
| 12 | Arquivo grande sem destino independente? | **Sim — bloqueio** | Bundle de 117 MB e pacote de 437 MB só neste disco |
| 13 | Configuração essencial sem procedimento de recuperação? | **Não** | `docs/operacao/RESTAURACAO-POS-FORMATACAO.md` |
| 14 | Backup que reside exclusivamente neste computador? | **Sim — bloqueio** | Pacote externo e os dois bundles |
| 15 | Automação ainda alterando arquivos após a última captura? | **Não** | 2 automações, ambas desabilitadas manualmente; últimos disparos em 07/12 15:10Z e 08/12 16:04Z, anteriores às capturas |

## 5. Itens descartáveis comprovados

Classificados como reproduzíveis e **não** incluídos no pacote:

- 6.546 arquivos em `.workspace/tmp` (1.935.883.263 bytes): caches de npm, cache de
  compilação do Node, cache de Python, perfis de navegador, diretórios de puppeteer e
  `home`/`temp` de execução. Nenhum deles está publicado, e nenhum é conteúdo de projeto.
- 2 tarballs de FFmpeg (`op22/ffmpeg-linux-x64.tar.gz` e `op22/ffmpeg-6.0.1.tar.xz`,
  99.494.525 bytes): reinstaláveis por download autorizado.
- 9 arquivos `.zip` de logs de execução do GitHub Actions em `hf005/cache/gh/`
  (6.314.865 bytes): as versões sanitizadas em texto estão publicadas; os arquivos brutos
  podem ser rebaixados do GitHub enquanto os runs existirem (retenção de 90 dias).

Cobertura conferida: os 10.261 arquivos não publicados de `.workspace/tmp` estão
exatamente divididos entre essencial (3.715) e reproduzível (6.546), sem sobra nem falta.

## 6. Estado das automações

- `R4.2 — driver de presets comerciais`: **desabilitada** (pausa manual).
- `QODER-03 Development`: **desabilitada** (pausa manual).
- Nenhuma outra automação existe nesta estação.
- Não reativar nenhuma delas antes da formatação.
