# Python

Candidate checks. Example limits are project policy.

## Select the tools

1. Keep Black if it is the existing formatter.
2. For a new setup, use Ruff for formatting and lint checks.
3. Use only one formatter for each file.
4. Keep the existing import organizer.

## Configure the checks

- PLR0915: Check function statement count. Setting: 40 statements maximum, example only.
- C901: Check McCabe complexity. Setting: 15 maximum, example only.
- E701 and E702: Report multiple statements on one line. Setting: Enabled.
- I rules: Check import organization. Setting: Use only if Ruff owns import checks.
- Keep stricter existing limits.
- Do not enable rules that conflict with the formatter.
- Do not use a physical-line limit as the function-size check.
- Do not treat the example values as research findings.

## Review the code

1. Check the indentation after each change.
2. Check dense comprehensions for separate operations.
3. Check exception flow.
4. Check that resource scopes remain correct.

### What the checks miss

These checks do not locate intent boundaries inside a function. C901 measures McCabe complexity. It does not measure cognitive complexity.

## Alternative

Pylint R0915 also checks statement count. Use that check if the repository already uses Pylint.

## Configuration

Merge these settings into pyproject.toml. Add the I rules only if Ruff owns import checks. Preserve the existing rule selection.

### pyproject.toml

```toml
[tool.ruff.lint]
extend-select = ["C901", "PLR0915", "E701", "E702", "I"]

[tool.ruff.lint.pylint]
max-statements = 40

[tool.ruff.lint.mccabe]
max-complexity = 15
```

## Check commands

```text
ruff format --check .
ruff check .
```
Use the pinned project environment. If Black is the formatter, use its existing format-check command. Run the existing tests separately.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- Ruff: formatter and conflicts: https://docs.astral.sh/ruff/formatter/
- Ruff: PLR0915: https://docs.astral.sh/ruff/rules/too-many-statements/
- Ruff: C901: https://docs.astral.sh/ruff/rules/complex-structure/
- Ruff: E701: https://docs.astral.sh/ruff/rules/multiple-statements-on-one-line-colon/
- Ruff: E702: https://docs.astral.sh/ruff/rules/multiple-statements-on-one-line-semicolon/
- Pylint: R0915: https://pylint.readthedocs.io/en/stable/user_guide/messages/refactor/too-many-statements.html

Tool documentation was reviewed on 25 October 2026.
