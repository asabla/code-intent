# HTML / CSS (supplementary)

Candidate checks. Example limits are project policy.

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

### What the checks miss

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
