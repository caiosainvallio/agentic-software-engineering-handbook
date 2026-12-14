# Reporting a decision

Use the requested review format. A finding should let another engineer reproduce the problem without trusting your narrative. Cite the smallest relevant changed location. Keep optional improvements separate. Do not expose reserved inputs or credentials.

When a failure could recur, recommend one intervention at the earliest point that can reliably detect it. Prefer a runnable check for a mechanical rule. If judgment is required, identify the missing decision and its owner. Keep the prevention proposal separate from today's release decision. State whether you tested it.

## Illustrative finding

**High · exporter.py, write_rows, line 48. A second line for the same invoice disappears.** With two distinct items under invoice 17, the new map keyed by invoice ID overwrites the first item. The approved item-level export requires both. In an isolated copy, run `report export two-items.json` and parse the CSV. The base returns item IDs 3 and 8. The candidate returns only 8. The screen still displays both. Emit one row per item.

**Hold integration and dependent distribution.** Retest repeated invoices and the single-item path on the correction. Previously generated exports may need replacement. The reporting owner should identify recipients before any resend.

**Proposed regression, unrun.** The updated test counts invoices, so it passes even when an item disappears. In the export suite, assert that invoice 17 contains item IDs 3 and 8 exactly once each. A writer that drops or duplicates an item must fail. A writer that emits 8 before 3 must pass if order is unspecified.

## Illustrative clean result with a gap

No actionable defects found in the reviewed diff. On base B and candidate C, a local replay of historical and fresh records preserved identities and totals. C also passed the new repeated-item case and rejected the intentionally truncated fixture. Its different ordering is allowed by the contract. Recommend integrating C for that scope.

Distribution remains undecided. I received an archive without a build identity and could not connect it to C. The release owner can supply the matching artifact and rerun the consumer check on that archive. No distribution was performed.

## Reusable short form

- Findings in descending impact, or explicit absence within scope
- Decision by requested stage and owner of the next action
- Base, candidate, environment, expected versus observed result and reproducer
- Missing checks and why they matter, residual risk and recovery if relevant
- Smallest correction or observation that changes the answer
