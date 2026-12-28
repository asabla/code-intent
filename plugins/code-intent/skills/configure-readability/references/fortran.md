# Fortran

Candidate checks. Repository validation required.

## Select the tools

1. Identify fixed-form and free-form files.
2. Select a formatter compatible with each source form.
3. Review preprocessor use before automatic fixes.

## Configure the checks

- fprettify: Check a consistent whitespace result. Setting: Fortran 90 or later.
- Compiler and tests: Keep syntax and behavior checks. Setting: Existing build task.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Separate numerical preparation from computation.
2. Check array shape and evaluation behavior.
3. Keep units and numerical constraints clear.

### What the checks miss

fprettify targets modern Fortran. Do not apply it blindly to fixed-form legacy source. It does not check responsibility.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
Run the existing formatter verification task.
Build with the pinned compiler settings.
Run the numerical regression tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- Fortran-lang: fprettify: https://github.com/fortran-lang/fprettify

Tool documentation was reviewed on 25 October 2026.
