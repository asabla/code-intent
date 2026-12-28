---
name: review-readability
license: MIT
description: Review a diff, file or function for unclear intent, mixed responsibilities, confusing flow and readability regressions. Use for feedback or a read-only readability audit. Leave edits and tool setup to separate requests.
---

# Review readability

Return a read-only review of the requested scope. Do not edit files, run fixers, install tools or change repository settings.

1. Read the applicable repository instructions and identify the review target. For a diff, inspect the surrounding function and relevant callers. Distinguish new problems from existing code. Ask for the target if no scope is apparent.
2. Summarize the intended operation in one sentence. Trace the success path, failure exits, side effects and cleanup. Find the first place a reader would have to reconstruct the intent from distant statements.
3. Check each group of statements. Keep an operation next to its error check. Look for independent operations that run together, related statements separated by noise, and comments that only restate the code. Where local conventions permit, suggest one blank line between unrelated groups.
4. Check each function. Can a reader name its responsibility precisely? Look for unrelated work hidden behind vague names, dense expressions that conceal evaluation order, and branches that combine decisions with unrelated effects. A short sequence of calls can be a coherent orchestration step.
5. Recommend the smallest useful change. Prefer a local name or clearer grouping when that suffices. Suggest extraction when you can name a distinct operation and specify its inputs, result and failure behavior. Avoid creating pass-through helpers to lower a metric.

Consult [profile examples](references/examples.md) for Go, Python and TypeScript when deciding whether spacing alone makes a sequence clear. Respect the project's formatter. Treat numeric limits as policy choices and metrics as prompts to inspect the code.

## Report

Lead with findings ordered by impact. Give each finding a file and line or symbol, the reader's likely misunderstanding, and a concrete improvement that preserves behavior. Identify any uncertain assumption. Distinguish enforced rules from judgment calls. If the code is already clear, say so and state what you reviewed. Do not manufacture a finding to fill the report.
