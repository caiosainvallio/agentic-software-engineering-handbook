# Optional local handoff · Python 3.11+

Use this only when matching a frozen set of cases to files is useful. From either package root run the following synthetic example.

```sh
python3 scripts/handoff.py plan example/plan.json
python3 scripts/handoff.py review example/plan.json example/observations.json --candidate example/change.md --artifact example/bundle.md --target sandbox
```

Expect integration and release eligible **for the supplied claims**. The example uses text stand-ins. Edit a copy of the bundle and repeat. Integration stays eligible and release becomes insufficient. Inspect [plan](../example/plan.json) and [observations](../example/observations.json) for the exact fields.

1. Agree intent, base, owner, boundaries and forbidden effects. Freeze the plan with a unique ID, stage, input, expectation and independent oracle per material case. List unresolved items as `{"stage":"release","question":"Who verifies restoration?"}` in `open`. Preserve the original digest separately. After a decision, version the plan and re-evaluate affected claims.
2. Capture the actual candidate as a file, e.g. a complete reviewed source archive including relevant new files. For release also identify the exact distributable and destination. Compute lowercase hashes with `shasum -a 256 FILE` or `sha256sum FILE`. Hash raw bytes. Keep the same line endings.
3. Independently exercise the cases. Record result (`pass`, `fail` or `unknown`), observation and the relative path and digest of its witness within the observations directory. Omit unavailable cases. For integration alone omit release results, `artifact_sha256` and `target` from the report and omit both release options. Use trusted local files.
4. Compare the plan digest to the independently retained value. Read witnesses and check actual outputs, identity, scope, recovery and authority. Keep adverse observations visible even when evidence becomes stale. Investigate before proceeding.

Exit 0 means a structurally complete plan with no open items, or eligible coverage through the requested stage. Exit 1 means open items, a bound failure (hold) or insufficient coverage. Missing or changed files invalidate affected claims. A release requires release cases and inherits integration blockers. Exit 2 means invalid invocation or input. A malformed report is unusable.

This tool neither runs a candidate nor authenticates an author. A fabricated observation can match its hash. It cannot detect an omitted requirement, prove an artifact was built from a candidate, grant authority or evaluate the meaning of evidence. Keep the human decision and provenance record separately.
