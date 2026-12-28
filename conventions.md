# Readability conventions

Copy the relevant bullets into your project's instructions. Adapt spacing and thresholds to your formatter and project policy.

- Give each function one clear responsibility. Use names that describe what an operation accomplishes.
- Keep an operation beside its error check. Separate unrelated steps with one blank line where the formatter permits.
- Use conventional multiline control flow. Name intermediate results when they clarify a decision. Preserve evaluation order and resource lifetimes.
- Explain constraints and surprising decisions in comments. Remove comments that repeat the code.
- Extract a helper when its name describes a meaningful operation. Treat size and complexity warnings as reasons to inspect the code.
- Keep existing checks and stricter limits. Record a specific reason for any narrow exception.
