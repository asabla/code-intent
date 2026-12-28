---
name: refactor-readability
license: MIT
description: Edit existing source code to clarify intent, group related operations, simplify dense expressions or extract responsibilities while preserving behavior. Use for requested readability refactors, not a read-only review or changes to tooling.
---

# Refactor for readability

Work on the requested handwritten code. Leave generated files, vendored code, unrelated edits and tooling configuration alone.

## Establish the behavior to preserve

- Read the repository instructions, nearby code, relevant callers and tests. Identify formatter and test commands already in use.
- Trace inputs, results, side effects, resource lifetimes, evaluation order and failure paths. Note public contracts, concurrency, security checks and accessible behavior where relevant.
- Run a focused baseline when feasible. For a risky extraction, identify a behavioral test that would catch a changed result, exception, cleanup step or call order. Add one only if the existing tests leave a meaningful gap.

## Choose the smallest change that clarifies the operation

1. Keep related declarations, their use and immediate error checks together. Narrow variable scope. Use conventional multiline control flow. Where the formatter permits, leave one blank line between unrelated operations.
2. Name intermediate results when a dense expression hides a decision. Preserve short-circuit evaluation, laziness and the number of times each expression runs.
3. If grouping still leaves unrelated responsibilities, extract an operation with a specific name and a clear contract. Keep orchestration visible. Preserve validation before persistence and cleanup on every exit. Avoid moving a return, defer, lock, transaction or exception handler across a boundary that changes its effect.
4. Use comments for reasons and constraints. Remove redundant narration only within the changed code. Avoid splitting functions to meet arbitrary size targets.

See [grouping and extraction examples](references/examples.md) when working through a load, validate and save sequence. Stop when the existing structure already communicates its intent.

## Verify and report

Run the project's existing formatter on touched files where appropriate, relevant tests and available quality checks. Inspect the final diff for unrelated churn, altered public behavior, reordered operations and unnecessary wrappers. Report what changed, how behavior was checked, baseline failures and anything unverified. If a desired change would alter behavior, leave it out and explain the tradeoff.
