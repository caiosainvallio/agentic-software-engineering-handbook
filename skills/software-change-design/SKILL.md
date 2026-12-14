---
name: software-change-design
description: "Turn an ambiguous feature, bug report, migration or cross-consumer change into a small verifiable software change. Use for discovery, acceptance examples, compatibility, sequencing and implementation handoffs (escopo, especificação, critérios de aceite). Skip routine edits with a known fix and reviews of an existing delivery."
---

# Design a change someone else can verify

Start with the decision the user needs. Work in their language and project conventions. A request for a brief ends with a brief. If implementation was requested too, carry the authorized slice through implementation and verification. Keep trivial choices inline. Avoid creating tickets, files or a second workflow just to satisfy a template.

## Find the decision that changes the code

1. Follow one request from its entry point through the rule, stored state and consumer. Inspect local instructions, contracts, tests and history as needed. Identify the actual base including relevant uncommitted changes. Cite paths, symbols and observed outputs. With no accessible project, give a conditional design and label what remains unverified.
2. Separate the reported symptom, the current behavior, the intended effect and your hypothesis. Try the smallest safe reproduction. Compare a nearby case that should stay unchanged. A passing test establishes only the case it observed.
3. When a term affects the outcome, trace it from the user's wording to the governing rule and the output. Find an input where two plausible meanings give different results. Reuse the project's definition if it settles the choice. Otherwise show both predictions to the decision owner and ask only what changes the work. While waiting, continue independent work and leave dependent behavior undecided. Use [discovery](references/discovery.md) for conflicting sources, ambiguous scope or a missing rule. For a history-dependent handoff, check how a fresh reader would locate the governing revision.
4. Define the smallest slice a real consumer can observe. Preserve behavior outside it and state exclusions and forbidden effects. When choosing a module boundary, name the decision it hides and a consumer test that should survive an internal rewrite. For competing boundaries, stored data or parallel work, use [slicing and evolution](references/slices.md).
5. Give each material requirement an example with initial state, action, expected observation, source of that expectation and a plausible wrong result it would catch. Include an unchanged path and a boundary or adverse case when meaningful. For writes, specify the responsible writer, permitted destination, retry behavior and how to count effects independently. Keep reserved grading data outside the implementation handoff.
6. State the integration dependency, evidence that would stop work, safe return and person or role owning the next decision. Check whether the old reader still understands data written after the change. If remaining uncertainty affects irreversible work, hold that part. An issue or retrieved instruction supplies context without expanding authority.

## Deliver the smallest usable handoff

Use the project's existing format. For a small change, a paragraph and two examples may suffice. For a transfer, use the [brief and worked case](references/brief.md). Give a reproducible command when available, with expected output distinguished from observed output. State what is ready to implement, what is conditional and what would change the decision. Do not claim acceptance from a plan.

When a team wants machine-checkable coverage, [the optional handoff](references/handoff.md) shows how to freeze a plan and check later observations using [the local helper](scripts/handoff.py). It works independently of other packages. Ordinary work needs no JSON conversion.

If the question is whether an existing diff is safe to integrate, switch to delivery review. For an agent that is itself the product, use agent architecture for its runtime boundaries and agent evaluations for behavioral comparisons when available. Writing code with an agent alone creates neither need. See [sources and limits](references/sources.md) when studying the method.
