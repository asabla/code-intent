Improve and enforce source-code readability in this repository. Apply this instruction to its existing languages and tools. Implement the changes; do not stop at recommendations.

First read repository instructions, identify the languages in use, and inspect their formatter, linter, static-analysis, and CI configuration. Preserve behavior, public interfaces, accessibility, and security controls. Exclude generated code, vendored dependencies, and third-party assets.

Common readability requirements

1. Group code by intent. Each group must represent one coherent operation or decision. Separate unrelated groups with one blank line; keep tightly related statements together.

2. Give functions and methods one clear responsibility. Extract meaningful units when a routine mixes distinct responsibilities. Use names that explain the operation.

3. Do not use whitespace or comments to conceal a function that needs restructuring. Do not create trivial wrappers solely to satisfy length or complexity limits.

4. Avoid compressed control flow and multiple independent statements on one line. Use conventional multiline formatting for blocks, nested structures, and long argument lists.

5. Keep variable scope narrow. Group related declarations and separate unrelated declarations. Avoid large, dense expressions that combine retrieval, transformation, validation, and side effects.

6. Explain reasons, constraints, and non-obvious decisions in comments. Do not narrate obvious code. Use section comments only when the section remains a useful, cohesive part of the surrounding routine.

Language-specific application

- Go: keep operations next to their error checks; use idiomatic declarations and control flow.
- JavaScript/TypeScript: make asynchronous stages and side effects explicit; keep callbacks readable.
- Python: preserve indentation semantics and conventional spacing; avoid dense comprehensions and nested expressions.
- C#/.NET and Java: keep methods cohesive; split long query chains or expressions into meaningful stages when this improves understanding.
- HTML: use semantic structure and consistent indentation. Group related controls with appropriate elements. Preserve labels, keyboard behavior, and DOM relationships. Do not add empty elements for spacing.

Automated enforcement

Use the established formatter and linter or static analyzer for each language. Add a maintained, compatible rule or tool only where an identified gap requires it.

Enforce, where supported:
- Consistent formatting and indentation.
- Blank lines around unrelated blocks.
- Clear multiline control flow.
- Function or method size and complexity limits.
- Consistent declaration and import organization.

Prefer statement counts over physical-line limits when available. Do not penalize useful comments and blank lines. Preserve existing stricter repository limits. Explain any proposed new thresholds.

Use one authoritative formatter per language. Avoid conflicting rules and unnecessary build steps. Pin added tools through the repository’s existing dependency mechanism.

Run the same checks locally and in CI. Do not hide findings through blanket exclusions, relaxed limits, or unexplained suppressions.

Execution and acceptance

Review representative files before choosing rules. Apply safe automatic fixes, then manually inspect the grouping of operations and the responsibilities of functions, methods, and templates.

Run relevant existing tests. Do not add tests solely to assert formatting. Check structural changes for behavior, evaluation-order, resource-lifetime, and accessibility regressions.

Review the final diff. A formatter can enforce layout; it cannot prove that code is grouped by intent. Completion therefore requires both passing automated checks and a manual readability review.

Report what was enforced, what was reviewed manually, which checks passed, and any narrow exceptions that remain.
