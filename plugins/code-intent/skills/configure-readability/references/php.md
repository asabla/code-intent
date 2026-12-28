# PHP

Candidate checks. Repository validation required.

## Select the tools

1. Keep the existing PHP formatter.
2. Add spacing rules only if the current formatter supports the policy.
3. Keep the pinned PHP version.

## Configure the checks

- PHP CS Fixer: Check layout and selected statement spacing. Setting: Project rule set.
- blank_line_before_statement: Require spacing before configured statement types. Setting: Select only useful boundaries.
- Existing static analysis: Keep the current correctness checks. Setting: Repository configuration.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Check each method responsibility.
2. Keep database and other side effects explicit.
3. Keep validation next to the related operation.

### What the checks miss

Statement-type spacing cannot identify related work. Static type analysis is not a readability or responsibility score.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
php-cs-fixer fix --dry-run --diff
# Run the existing PHP analyzer and tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- PHP CS Fixer: statement spacing: https://cs.symfony.com/doc/rules/whitespace/blank_line_before_statement.html
- PHPStan: usage: https://phpstan.org/user-guide/getting-started

Tool documentation was reviewed on 25 October 2026.
