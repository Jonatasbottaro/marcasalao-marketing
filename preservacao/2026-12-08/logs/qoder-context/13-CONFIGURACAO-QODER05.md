# 13 — Configuração preparada da automação QODER-05 (Context Agent)

QODER-05, ETAPA J + §30 Q/G21. **Preparação apenas.** A missão proíbe explicitamente "criar
automação recorrente QODER-05" e "ativar QODER-04 recorrente sem autorização específica" **[§5]**.
Nenhum job foi criado, editado ou habilitado **[medido: nenhuma chamada a `qoder_cron` de
escrita; o painel continua com `5d018f81` desativado e `83157160` ativo]**.

## 1. Papel proposto (não ativado)

**Context Agent** = sessão recorrente que **não executa tarefa de projeto**; mantém o contexto
consistente: confere se os documentos canônicos batem com o estado, se o backlog versionado
existe, se atestação/trava estão coerentes, e **propõe** correções documentais. Direitos: leitura
+ escrita em `docs/` e no registro de estado **somente** via `qoder_continuity.py`; **nenhum**
direito de commit, push, PR, merge, render, publicação ou alteração de allowlist **[deriva de §5]**.

Por que separado do Driver: o driver de execução (QODER-03) falhou 7× por **continuidade de
posse**, não por falta de contexto **[medido: `RUN-HISTORY.jsonl` + `BLOCKERS.json`]**. Misturar
manutenção de contexto no mesmo tick aumenta o custo de cada recusa. **[declarado como
justificativa de desenho]**

## 2. Especificação do job (para aprovação futura)

```jsonc
{
  "name": "QODER-05 — Context Agent (manutenção de contexto, sem execução de tarefa)",
  "schedule": { "cron": "25 6,18 * * *", "note": "2×/dia, fora da janela do driver (tick em :10)" },
  "workspace": "<RAIZ resolvida por git rev-parse --show-toplevel>",
  "permissions": "Auto Approval NÃO; modo padrão com aprovação por fase",
  "promptSource": ".workspace/logs/qoder-context/14-PROMPT-RECORRENTE-QODER05.md",
  "controlPlane": "<RAIZ>/control-plane.json",
  "writes": ["docs/**", ".workspace/logs/qoder-context/**"],
  "forbidden": ["commit", "push", "PR", "merge", "deploy", "render", "allowlist", "publish",
                "editar jobs do agendador", "ampliar permissões", "escrever fora de <RAIZ>"],
  "gates": ["git status --short inalterado além do permitido",
            "domain-check exit 2 => aborta sem escrever",
            "atestação válida <= 24h"],
  "budget": { "tokensPorExecucao": 120000, "subagentes": 0, "duracaoMaxMin": 20 },
  "stopCondition": "2 execuções seguidas recusando o mesmo motivo => pausa e pede decisão do titular"
}
```

**[declarado como proposta]** — campos como `budget` e `stopCondition` não existem no mecanismo de
agendamento do app; são requisitos que o prompt e o supervisor precisam impor **[medido: o
registro do job guarda nome, prompt, agenda e modo; não guarda orçamento]**.

## 3. Por que 2×/dia e não horários cheios

O tick do driver é às :10 de cada hora **[medido: ticks 07:10, 08:10, 09:10, 10:10, 15:10Z em
07/12]**. Colisão real aconteceu quando a sessão das 06:29Z abriu T-066/T-067 **sem** segurar a
trava, e o risco apontado foi exatamente o tick seguinte **[histórico: memória de projeto]**.
Escolher :25 e janela 06/18Z mantém o Context Agent fora do ponto de contenção. **[deduzido dos
horários medidos]**

## 4. Condições para ativação (todas externas a esta missão)

1. Titular autoriza a criação do job **(G21 exige "proposto sem ativação prematura")**.
2. Doc 08 executado: `tools/qoder_continuity.py` + `docs/planejamento/*` **versionados** — sem
   isso a estação agendada não tem contrato **[medido: F11, nada na main]**.
3. Atestação com procedimento de renovação aceito (uma das 4 alternativas do doc 05 §4).
4. `control-plane.json` criado em **cada** estação que rodar o job **[medido: CTX-17 recusa sem
   ele]**.
5. Decisão sobre os pendentes do titular (main 252 atrás, `%TEMP%/audit_all_16b.json`,
   `requireSrt`, hash `c1efc9a4…`).

## 5. Alternativa recomendada antes de criar QODER-05 recorrente

**Não criar.** A mesma utilidade vem de: (a) integrar a branch da R4.2 na main (F11), (b)
versionar backlog + findings (doc 03 §4), (c) um passo de contexto no prompt do driver existente
2×/dia. Um job novo multiplica superfícies de falha e consumo de inferência — que é o que o §13
pede para reduzir **[declarado]**. Esta é a recomendação que vai no parecer G21 do relatório final.

## 6. G21 (Context Agent proposto sem ativação prematura) — parecer

**GO**: especificação completa, com proibições, gates, orçamento e condições de ativação; nenhum
job criado ou alterado **[medido]**.
