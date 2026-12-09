# Preservação MKT-BACKUP-01B — 09/12/2026

Este diretório publica as evidências da missão **MKT-BACKUP-01B** (consolidação final,
pacote externo e decisão de formatação), que não fazem parte da `main`.

- Base desta branch: `main` @ `b8156c7b9e8bd73601ae3dae0cad398fd5b65f99`.
- Origem: `<RAIZ>/.workspace/logs/pre-format-backup/` e `<RAIZ>/.workspace/tmp/mktbackup/`
  desta estação.
- **Sanitização aplicada:** caminhos absolutos da estação trocados por `<RAIZ>` e endereços
  de e-mail mascarados (`joa***@dominio`), exceto `@github.com`. Os originais íntegros
  permanecem no disco da estação e no pacote externo, e **não** estão nesta branch.
- `MANIFESTO.sha256` cobre `logs/pre-format-backup/` e `MANIFESTO-SCRIPTS.sha256` cobre
  `scripts/`. Formato de ambos: `<sha256>  <bytes>  <nome-sem-pasta>`, calculado sobre os
  **blobs do Git** (após a normalização de fim de linha), não sobre os arquivos do disco.
- Publicado neste lote: 54 arquivos de evidência e 80 scripts.
- Os scripts são as ferramentas que produziram as medições; alguns são sondas pontuais de um
  passo específico, e estão aqui por reprodutibilidade, não como código de produção.

Verificar um nome publicado:

```sh
git -C <clone> cat-file blob <ref>:preservacao/2026-12-09/logs/pre-format-backup/<NOME> \
  | sha256sum
```

As evidências não autorizam formatar, publicar, agendar, implantar, mesclar código não homologado
nem reativar automações. Elas são registro de medição.
