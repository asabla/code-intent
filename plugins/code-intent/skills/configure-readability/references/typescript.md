# JavaScript / TypeScript

Candidate checks. Example limits are project policy.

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

### What the checks miss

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
