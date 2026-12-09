# Preservação MKT-BACKUP-01B — 09/12/2026 (lote de fechamento)

Este diretório publica as evidências da missão **MKT-BACKUP-01B** (consolidação final, pacote
externo e decisão de formatação), que não fazem parte da `main`.

- Base histórica desta branch: `main` @ `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99`.
- Origem: `<RAIZ>/.workspace/logs/pre-format-backup/` e `<RAIZ>/.workspace/tmp/mktbackup/`
  desta estação.
- **Sanitização aplicada:** caminhos absolutos da estação trocados por `<RAIZ>`, pasta do usuário
  por `<HOME>`, nome da conta de usuário por `<CONTA>` (inclusive dentro dos literais que os
  próprios scripts usam como padrão de busca) e e-mails mascarados (`joa***@dominio`), exceto
  `@github.com`. O gate de sanitização aborta o `commit-tree` se qualquer blob do subtree ainda
  contiver caminho de estação, nome de conta ou e-mail cru. Os originais íntegros permanecem no
  disco da estação e no pacote externo, e **não** estão nesta branch.
- `MANIFESTO.sha256` cobre `logs/pre-format-backup/` e `MANIFESTO-SCRIPTS.sha256` cobre
  `scripts/`. Formato de ambos: `<sha256>  <bytes>  <nome-sem-pasta>`, calculado sobre os
  **blobs do Git** (após a normalização de fim de linha), não sobre os arquivos do disco.
- Conteúdo deste subtree: as medições 01–58 e os scripts que as produziram. Os números citados
  no relatório final apontam para estes arquivos pelo nome.
- Auto-referência deliberada: o recibo que publica este lote (`58-PUBLICACAO-EVIDENCIAS-3.json`)
  não pode estar dentro do commit que o cria; ele existe no pacote externo e na branch só entra
  se houver um lote posterior. O mesmo vale para o SHA-256 do bundle 3.

Publicação sempre em *fast-forward*: o pai é lido vivo do `git ls-remote` antes de cada
`commit-tree`, e nenhuma força, reescrita ou exclusão foi usada nesta branch.

Estas evidências **não** autorizam formatar, publicar, agendar, implantar, mesclar código não
homologado nem reativar automações. São registro de medição.
