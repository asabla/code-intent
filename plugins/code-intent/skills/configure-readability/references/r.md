# R

Candidate checks. Repository validation required.

## Select the tools

1. Keep the existing formatter and compiler settings.
2. Pin each added tool.
3. Verify support for the repository dialect.

## Configure the checks

- styler: Apply the chosen R layout. Setting: Project style.
- cyclocomp_linter: Check cyclomatic complexity. Setting: Explicit complexity_limit.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Separate data preparation from analysis.
2. Check pipeline stages and missing-value behavior.
3. Check evaluation behavior after function extraction.

### What the checks miss

The complexity check does not identify intent groups. Formatting is separate from statistical correctness.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

### Selected R linter

```r
lintr::cyclocomp_linter(complexity_limit = 15L)
# This value is an example, not a universal limit.
```

## Check commands

```text
Run the existing styler verification task.
Run the configured lintr checks.
Run the existing R tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- styler documentation: https://styler.r-lib.org/
- lintr: cyclocomp_linter: https://lintr.r-lib.org/reference/cyclocomp_linter.html

Tool documentation was reviewed on 25 October 2026.
