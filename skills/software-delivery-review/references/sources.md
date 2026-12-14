# Further reading

- [Google, Code Review](https://abseil.io/resources/swe-book/html/ch09.html) discusses human judgment and ownership. Use it to separate a defect from a stylistic preference.
- Matt Pocock's [Code Review](https://www.aihero.dev/skills-code-review) separates the request from project standards. His [PR guidance](https://www.aihero.dev/skills-pr) connects reach to reversibility. [Retro](https://www.aihero.dev/skills-retro) suggests ways to prevent recurring review findings.
- [Martin Fowler, Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) gives a migration sequence. Exercise the interval in which old and new readers coexist.
- [AWS Builders’ Library, Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explores identity and repeated intent. Count durable effects independently.
- [Google SRE Workbook, Canarying Releases](https://sre.google/workbook/canarying-releases/) discusses limited exposure and comparisons. Choose signals for the actual failure mechanism.

The three recommendations and optional local file format are conventions of this package. Project requirements and the responsible decision maker determine what is acceptable.
