# Contrato de disponibilidade de mídia — do `presentOnDisk` booleano a um estado verificável

- **Data:** 02/12/2026 · **Base:** `origin/main` @ `f07c1c9`
- **Origem:** achado da N-004 ao cruzar os checklists de publicação com o disco real.
- **Natureza:** proposta de contrato e critérios de teste. **Nenhum gerador, schema ou checklist histórico foi alterado.**

## 1. O achado, quantificado

Cruzamento de todos os pacotes de publicação com o disco desta estação:

| Medida | Resultado |
| --- | --- |
| Pacotes com `media[kind=video]` | 14 |
| Declaram `presentOnDisk: true` | **14 (100%)** |
| Declaram `sha256_disk_ok: true` | **14 (100%)** |
| Têm o MP4 em `path` (delivery) | **0** |
| Têm o MP4 em `archivePath` (`.workspace/archives`) | **0** |

Verificação repetida em 02/12/2026: 14 checklists, 14 entradas de vídeo, 14 com `presentOnDisk: true`, 0 MP4 presentes e 0 MP4 rastreados (`git ls-files '*.mp4'` = 0).

Exemplo literal (`multitrack-hub/camp-shorts-rateios-002`):

```json
{
  "kind": "video",
  "path": "02-reels-shorts/deliveries/multitrack-hub/camp-shorts-rateios-002/camp-shorts-rateios-002.mp4",
  "archivePath": ".workspace/archives/camp-shorts-rateios-002/camp-shorts-rateios-002.mp4",
  "resolvedFrom": "archive",
  "sha256": "f364e281…eb1109",
  "bytes": 354015,
  "sha256_disk_ok": true,
  "presentOnDisk": true
}
```

## 2. Diagnóstico — o campo não é mentiroso, é atemporal

`presentOnDisk` foi provavelmente verdadeiro **no momento em que o checklist foi gerado**: o arquivo estava no archive. O problema é que o checklist:

1. **não registra quando foi gerado** — não há `generatedAt` no documento;
2. **aponta para `.workspace/archives`**, que é local por desenho, ignorado pelo Git (`.git/info/exclude:10`) e removido na limpeza de cada tarefa;
3. **usa booleanos sem escopo temporal** (`presentOnDisk`, `sha256_disk_ok`), que o leitor interpreta como estado presente.

Resultado: um documento versionado afirma "presente e íntegro" sobre um arquivo que não existe em nenhuma estação depois da limpeza. O leitor não tem como distinguir snapshot de estado atual.

## 3. Por que isso é grave

| Consumidor | O que conclui hoje | Risco |
| --- | --- | --- |
| QA humano | "o MP4 está aqui, posso revisar" | perde tempo procurando arquivo inexistente |
| Publicação | "pacote completo, `presentOnDisk: true`" | tenta publicar um arquivo que não existe |
| Auditoria de release | "integridade verificada (`sha256_disk_ok`)" | verde falso |
| Outra estação | "o projeto tem a mídia" | descobre que não tem, depois de planejar |

É o mesmo padrão de defeito da faixa silenciosa: **um metadado que responde a pergunta errada**. Ali, "tem stream de áudio" ≠ "tem som". Aqui, "estava no disco" ≠ "está disponível".

## 4. Modelo proposto: dois eixos, quatro estados

O erro é tentar expressar disponibilidade com um booleano. Disponibilidade tem **duas dimensões independentes**:

- **Rastreamento:** o arquivo está versionado no Git? (portátil entre estações)
- **Presença:** o arquivo existe no disco **agora**, nesta estação?

E precisa de **duas testemunhas**: quando foi verificado e com qual resultado de integridade.

### 4.1 Os quatro estados

| Estado | Significado | Portátil? | Publicável? |
| --- | --- | --- | --- |
| **`versioned`** | rastreado no Git e presente no disco, hash confere | **sim** | **sim** |
| **`local-only`** | presente no disco, mas não rastreado (ex.: `.workspace/`) | **não** | só nesta estação, com registro explícito |
| **`missing`** | não está no disco e não está no Git | não | **não** |
| **`unverified`** | não foi verificado nesta leitura | desconhecido | **não** |

`unverified` é o estado **padrão**: ausência de verificação não é evidência de presença.

### 4.2 Esquema proposto

```json
"media": [{
  "kind": "video",
  "path": "02-reels-shorts/deliveries/<tenant>/<slug>/<slug>.mp4",
  "sha256": "…",
  "bytes": 354015,
  "availability": {
    "state": "versioned",
    "tracked": true,
    "present": true,
    "checkedAt": "2026-12-02T14:05:00-03:00",
    "integrity": "match",
    "resolvedFrom": "delivery"
  }
}]
```

Campos e regras:

| Campo | Tipo | Regra |
| --- | --- | --- |
| `state` | enum | um dos quatro; **derivado**, nunca escrito à mão |
| `tracked` | bool | resultado de `git ls-files --error-unmatch <path>` |
| `present` | bool\|null | `null` quando não verificado (nunca `false` por omissão) |
| `checkedAt` | ISO-8601 com fuso | obrigatório quando `present != null`; ausente em `unverified` |
| `integrity` | `match`\|`mismatch`\|`not-checked` | `match` só com hash recalculado no disco |
| `resolvedFrom` | `delivery`\|`archive`\|`git`\|null | de onde o arquivo foi lido |

### 4.3 Regras de derivação

```
presente && rastreado && integrity=match   → versioned
presente && !rastreado                     → local-only
!presente && verificado                    → missing
sem verificação                            → unverified
```

Invariantes:

- `state: versioned` **exige** `integrity: match`. Sem hash recalculado, é `local-only`/`unverified`.
- `state: missing` **exige** `checkedAt` — "não achei" precisa de data.
- `present: true` sem `checkedAt` é inválido por construção.
- O checklist **não** deve gravar `presentOnDisk`; se gravar por compatibilidade, que seja espelho de `availability.present` com `checkedAt` ao lado.

## 5. Regras de consumo

| Consumidor | `versioned` | `local-only` | `missing` | `unverified` |
| --- | --- | --- | --- | --- |
| QA de peça | revisar | revisar, anotando "local" | **bloquear** e pedir re-render | **verificar antes** |
| Empacotamento | empacotar | empacotar com aviso | **falhar** | verificar antes |
| Publicação | permitir | **exigir confirmação explícita** | **falhar** | **falhar** |
| Auditoria | verde | amarelo | vermelho | amarelo |
| Handoff | referenciar por caminho versionado | declarar que não viaja | declarar ausência | declarar não verificado |

Regra de ouro: **nenhum consumidor decide por booleano isolado**; todos leem `state`.

## 6. Compatibilidade e migração

1. **Não reescrever checklists históricos.** Eles são registro do que foi gerado; reescrevê-los apaga a evidência do problema.
2. Checkpoints novos passam a emitir `availability`; o campo legado `presentOnDisk` pode ser mantido como espelho, marcado `"legacy": true`.
3. Um comando de verificação (`--verify`) recalcula o estado sem tocar no documento original e grava um relatório separado — por exemplo `checklist-verify.json` com `checkedAt` e o resultado por mídia.
4. Enquanto a migração não acontece, **qualquer leitor humano deve tratar `presentOnDisk` como "estava presente quando foi gerado"**, nunca como "está presente agora".

## 7. Testes de aceite (para quem implementar — N-003)

| # | Cenário | Critério |
| --- | --- | --- |
| T1 | MP4 versionado no Git e no disco, hash correto | `state: versioned`, `integrity: match` |
| T2 | MP4 em `.workspace/archives`, fora do Git | `state: local-only`, `tracked: false` |
| T3 | Mesmo MP4 depois da limpeza do archive | `state: missing` **com** `checkedAt` |
| T4 | Checklist sem verificação de disco | `state: unverified`, `present: null` |
| T5 | Arquivo presente com hash divergente | `state` não pode ser `versioned`; `integrity: mismatch` |
| T6 | Lead de publicação com `state: missing` | pipeline **falha** com mensagem clara, não publica |
| T7 | Documento antigo, sem `availability` | leitor não presume presença; emite aviso |

## 8. Não-objetivos

- Não mover mídia, não apagar arquivo, não alterar `.gitignore` nem `.git/info/exclude`.
- Não decidir onde os masters devem viver — isso é a pendência de portabilidade (P1-4).
- Não alterar os 14 checklists existentes.
- Não implementar o gerador nesta branch.

## 9. O que este contrato resolve — e o que não resolve

**Resolve:** a ambiguidade do campo, o verde falso na auditoria e a leitura de "pacote completo" para pacote sem mídia.

**Não resolve:** a ausência dos MP4. Nenhum contrato cria arquivo; ele apenas impede que a ausência seja lida como presença.

## 10. Relação com a regra de portabilidade

A regra do projeto é explícita: arquivo necessário em outra estação **não pode** viver só em `.workspace/`. O estado `local-only` é, portanto, sempre um estado **transitório e não publicável fora desta máquina** — e o contrato deve dizê-lo no dado, não na cabeça de quem lê.

## 11. Aplicação imediata à NS-001

| Objeto | Estado em 02/12/2026 | Consequência |
| --- | --- | --- |
| v1 (aprovada, 47,0 s) | **`missing`** — hash `78017b98…e7816d` e 2.138.950 bytes registrados no índice; arquivo ausente | não revisar nem publicar nesta estação; recuperar da estação que renderizou ou re-renderizar |
| v2.7 (22,0 s) | **`local-only`** — 555.870 bytes, hash `86fe2a52…c46aae` | revisável nesta estação; não viaja sem transporte explícito |
| v2.8 (22,0 s) | **`local-only`** — 325.969 bytes, hash `8e2406f7…1962fc` | revisável nesta estação; candidata à homologação, sujeita a D-N1 a D-N4 |

Este é o primeiro caso real de uso do contrato: o documento versionado não pode afirmar "presente" sem `checkedAt`, e a v1 não pode ser lida como disponível só porque o índice antigo dizia que estava.
