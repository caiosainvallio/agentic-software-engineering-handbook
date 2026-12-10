# Implementation brief

Use only the fields that change the next person's decision.

| Field | What to preserve |
|---|---|
| Request and baseline | User, intended result, current path, revision and reproduction |
| Decision | Confirmed rule and source, assumption, unresolved question and owner |
| Slice | End-to-end effect, preserved behavior, exclusions, allowed writes |
| Acceptance | Case ID, input, action, expected observation, independent source, failure it catches |
| Execution | Dependencies, join, budget where relevant, first command, return trigger and owner |
| Handoff | Ready work, blocked work, evidence still required for integration and exposure |

## Worked example · Pausing a digest

Synthetic design. Support asks to “stop the morning digest while an account is paused”. A worker drains yesterday's queue. The account page already shows paused. The first question is whether queued mail should also stop. One example distinguishes the interpretations. A pause at 08:55 with a queued 09:00 message either suppresses that send or only affects the following day's jobs. No production mail is needed to resolve it.

Suppose product confirms suppression at dispatch and no backfill. The first slice checks current account state at the sender boundary and records a skipped attempt. Keep queue history. Exclude deleting jobs and changing billing. A scheduler-only patch would miss already queued mail.

| ID | Exercise in a fake destination | Expected independent observation |
|---|---|---|
| P | Queue, pause, dispatch | Zero new messages, one suppressed attempt for the account |
| A | Dispatch for an active neighbor | One message, unchanged recipient |
| R | Resume and process the next scheduled job | One new message and no delayed copy of the skipped job |

A timeout after provider acceptance needs its own reconciliation path if retry behavior changes. If an old worker can still drain the queue, keep it out of this account class before exposure. A safe withdrawal may require pausing dispatch pending reconciliation. Simply restoring the old sender can deliver messages the customer declined.

**Handoff in Portuguese**

> Podemos testar o envio em cópia com um destino fictício. A regra de produto cobre as mensagens já enfileiradas. A liberação depende de verificar os trabalhadores antigos e de demonstrar a pausa do envio. A proposta não inclui apagar a fila.

For the unresolved version of this request, deliver the two predictions and the safe investigation. Omit any claim that suppression is already policy.
