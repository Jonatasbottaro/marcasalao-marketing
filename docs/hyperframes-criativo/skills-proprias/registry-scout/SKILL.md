---
name: registry-scout
description: "Seleciona componentes do registry HyperFrames e mantém hashes de instalação no lock. Use para catalogar blocos, verificar geometria e instalar componentes somente com autorização e rede."
---

# Registry Scout

## Overview

Escolha componentes reutilizáveis sem prometer instalação offline. O registry, o download e a instalação podem exigir rede; o recálculo do lock é exclusivamente local.

## Wrapper obrigatório

Quando `renderers/hyperframes/scripts/hf.sh` existir, use-o para catalogar e instalar:

```bash
bash renderers/hyperframes/scripts/hf.sh catalog --json
bash renderers/hyperframes/scripts/hf.sh add <nome> --dir .
```

Se o wrapper ou o runtime não existirem, interrompa com mensagem clara. Não use outro cliente para contornar a configuração local. Instale somente após autorização explícita do titular e confirmação de rede. Não prometa que o catálogo ou o pacote está disponível offline.

## Workflow

1. Filtre o catálogo por tags e finalidade, não apenas pelo nome.
2. Confira geometria, dependências, licença/proveniência e compatibilidade com o tenant.
3. Inspecione o componente instalado antes de usá-lo.
4. Registre a escolha no inventário do projeto quando autorizado.
5. Recalcule os hashes das entradas instaladas.

## Lock offline

```bash
python .agents/skills/registry-scout/scripts/update-lock.py \
  --project-dir renderers/hyperframes --check
python .agents/skills/registry-scout/scripts/update-lock.py \
  --project-dir renderers/hyperframes
```

A primeira forma apenas verifica; a segunda atualiza `hyperframes.lock.json`. O script usa SHA-256, não acessa rede, rejeita caminhos fora do diretório do projeto e falha se um arquivo registrado desaparecer.

## Limites

Hash íntegro não significa qualidade visual, licença válida ou aprovação comercial. Não instale, substitua componentes ou altere o inventário sem autorização.

As entregas de vídeo seguem VIDEO CLEAN: zero áudio, sem legendas narrativas queimadas, com narração PT-BR separada em TXT. Texto gráfico editorial continua permitido. Validação técnica não substitui revisão visual humana nem aprovação comercial.

## Resources

- `scripts/update-lock.py` — verificação/atualização offline do lock, stdlib.
- `references/catalog-filter.md` — filtros por geometria e intenção visual.
