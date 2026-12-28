# Source-code readability instructions

Apply these instructions to handwritten source code in this repository.
Implement the required changes.

## 1. Inspect the repository

1. Read the repository instructions.
2. Identify the languages in use.
3. Inspect the formatter configuration.
4. Inspect the linter and static-analysis configuration.
5. Identify the local quality command.
6. Inspect the CI configuration.
7. Review representative source files.
8. Run the existing checks to record the initial result.

## 2. Keep the existing behavior

1. Keep the program behavior unchanged.
2. Keep public interfaces unchanged.
3. Keep error handling unchanged.
4. Keep accessibility and security controls unchanged.
5. Exclude generated code from these changes.
6. Exclude vendored dependencies and third-party assets.

## 3. Organize the code

1. Keep each operation in one group.
2. Keep each operation next to its error check.
3. Separate unrelated groups with one blank line.
4. Give each function one clear responsibility.
5. If a function has separate responsibilities, extract a meaningful function for each responsibility.
6. Use a name that identifies the operation.
7. Do not create a helper only to satisfy a metric.
8. Use conventional multiline control flow.
9. Do not put independent statements on one line.
10. Keep variable scope narrow.
11. Keep related declarations together.
12. Divide a dense expression into named stages when this improves understanding.
13. Use comments to explain reasons, constraints, and non-obvious decisions.
14. Do not add comments that repeat the code.
15. Do not use blank lines or comments to conceal separate responsibilities.

## 4. Configure the checks

1. Keep the existing formatter for each language.
2. Add a tool only if an identified gap requires it.
3. Verify each added rule against the pinned tool version.
4. Pin added tools through the existing dependency mechanism.
5. Select only rules that the repository needs.
6. Resolve conflicts between the formatter and the linter.
7. Prefer statement counts to physical-line limits when the tools support them.
8. Explain each proposed threshold.
9. Keep existing stricter limits.
10. Run the same checks locally and in CI.
11. Do not hide findings with blanket exclusions.
12. Do not increase limits to hide findings.
13. Give each necessary exception a narrow scope.
14. Record the reason for each exception.

## 5. Apply the changes

1. Apply safe automatic fixes.
2. Review the changed code for correct group boundaries.
3. Review each changed function for one clear responsibility.
4. Check the diff for accidental behavior changes.
5. Check evaluation order.
6. Check resource lifetime.
7. Check accessibility after template or interface changes.

## 6. Verify the result

1. Run the relevant existing tests.
2. Run the complete readability checks.
3. Do not add tests only to check formatting.
4. If a structural change creates a meaningful behavior risk, add or update a behavioral test.
5. Review the final diff for artificial function splitting.

## 7. Report the result

1. List the rules that the tools enforce.
2. Describe the manual review of intent groups and function responsibilities.
3. List the checks and tests that passed.
4. List each remaining exception with its reason.

## Research and policy

The research summary is available at https://asabla.github.io/code-intent/#research.
Numeric thresholds and the exact blank-line policy are repository decisions.
Do not describe these choices as universal research findings.

## Terms

- Intent group: statements that perform one operation or make one decision.
- Responsibility: the operation that a function or method performs.
- Formatter: a tool that changes code layout according to fixed rules.
- Linter: a tool that reports source-code rule violations.
- CI: continuous integration, which runs repository checks automatically.

A tool can check layout and metrics.
A reviewer must check whether each group expresses its purpose.

# Language policy: JavaScript / TypeScript

Policy status: Candidate checks. Example limits are project policy.

## Select the tools

1. Keep the existing formatter.
2. Keep the existing TypeScript parser.
3. Keep the existing type-aware checks.
4. Add only the ESLint Stylistic rules that the repository needs.

## Configure the checks

- @stylistic/padding-line-between-statements: Check blank lines between specified statement types. Setting: After block-like statements in the example.
- max-statements: Check function size. Setting: 40 statements maximum, example only.
- complexity: Check cyclomatic complexity. Setting: 15 maximum, example only.
- curly: Require braces around statement blocks. Setting: all.
- @stylistic/max-statements-per-line: Check compressed statements. Setting: 1 statement maximum per line.
- Keep stricter existing limits.
- Check the formatter output against the selected rules.
- Do not require a blank line after every variable declaration.
- Do not treat the example values as research findings.

## Review the code

1. Check the order of asynchronous operations.
2. Check the location of side effects.
3. Check callbacks for separate responsibilities.
4. Keep an operation with its validation.

Check limits

Statement types do not identify group purpose. The ESLint complexity rule measures cyclomatic complexity. It does not measure cognitive complexity.

## Alternative

Biome is another option. Its noExcessiveCognitiveComplexity rule checks cognitive complexity. Keep Biome if the repository already uses it.

## Configuration

Register @stylistic/eslint-plugin before these rules. Merge the rules into the existing configuration. Keep the parser and file selection.

### Existing ESLint rules

```jsonc
// Register @stylistic/eslint-plugin as "@stylistic" first.
// Merge these rules into the existing configuration.
{
  "max-statements": ["error", 40],
  "complexity": ["error", 15],
  "curly": ["error", "all"],
  "@stylistic/max-statements-per-line": ["error", { "max": 1 }],
  "@stylistic/padding-line-between-statements": [
    "error",
    { "blankLine": "always", "prev": "block-like", "next": "*" }
  ]
}
```

## Check commands

```text
prettier --check .
eslint . --max-warnings 0
```
Use the pinned package runner. If the repository uses Biome, use its existing check command. Run the existing tests separately.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- ESLint Stylistic: statement padding: https://eslint.style/rules/padding-line-between-statements
- ESLint: max-statements: https://eslint.org/docs/latest/rules/max-statements
- ESLint: complexity: https://eslint.org/docs/latest/rules/complexity
- ESLint: curly: https://eslint.org/docs/latest/rules/curly
- ESLint Stylistic: statements per line: https://eslint.style/rules/max-statements-per-line
- Prettier: empty-line behavior: https://prettier.io/docs/rationale#empty-lines
- Biome: cognitive complexity: https://biomejs.dev/linter/rules/no-excessive-cognitive-complexity/

Tool documentation was reviewed on 25 October 2026.
