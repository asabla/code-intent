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

# Language policy: HTML / CSS (supplementary)

Policy status: Candidate checks. Example limits are project policy.

## Select the tools

1. Keep the existing HTML formatter.
2. Select a validator that supports the template language.
3. Configure a supported transformer when the template needs one.
4. Keep the existing CSS formatter and Stylelint configuration.

## Configure the checks

- input-missing-label: Check that form controls have labels or accessible names. Setting: Enabled.
- prefer-native-element: Report supported role-based substitutes for native elements. Setting: Enabled.
- Formatter check: Check indentation and layout. Setting: Preserve significant whitespace.
- Stylelint: Check selected CSS source rules. Setting: Project configuration.
- Do not apply function-size limits to markup.
- Check associated scripts with the appropriate language tools.
- Do not ignore significant whitespace without a rendered-page check.
- Do not treat the example values as research findings.

## Review the code

1. Group related form controls with appropriate elements.
2. Keep labels and DOM relationships correct.
3. Check keyboard navigation.
4. Check focus behavior.
5. Do not add empty elements for spacing.
6. Group related CSS declarations.
7. Check cascade order after moving rules.

Check limits

Static checks find selected markup problems. They do not prove complete accessibility or correct visual grouping. CSS rule changes can alter the cascade.

## Alternative

Keep framework-aware validation if the repository already uses it. Validate rendered HTML when source templates do not show the complete structure.

## Configuration

Merge these rules into the installed configuration format. Set the actual template paths. Preserve the existing accessibility checks.

### Existing HTML-validate rules

```json
{
  "rules": {
    "input-missing-label": "error",
    "prefer-native-element": "error"
  }
}
```

## Check commands

```text
prettier --check "src/**/*.{html,css}"
html-validate "src/**/*.html" --max-warnings 0
stylelint "src/**/*.css" --max-warnings 0
```
Use the pinned package runner. Run the existing browser checks. Include a manual keyboard check.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- HTML-validate: input-missing-label: https://html-validate.org/rules/input-missing-label.html
- HTML-validate: prefer-native-element: https://html-validate.org/rules/prefer-native-element.html
- HTML-validate: CLI: https://html-validate.org/usage/cli.html
- Prettier: HTML whitespace sensitivity: https://prettier.io/docs/options#html-whitespace-sensitivity
- Prettier: CLI: https://prettier.io/docs/cli
- Stylelint: getting started: https://stylelint.io/user-guide/get-started

Tool documentation was reviewed on 25 October 2026.
