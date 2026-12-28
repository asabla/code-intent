# COBOL

Candidate checks. Repository validation required.

## Select the tools

1. Identify the COBOL dialect.
2. Identify fixed-format and free-format files.
3. Keep the existing source-form compiler settings.

## Configure the checks

- Compiler diagnostics: Check the selected dialect and source form. Setting: Existing build options.
- Format comparison: Check the agreed source layout. Setting: Compatible formatter, if available.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Give each paragraph a clear operation.
2. Check PERFORM ranges and fall-through behavior.
3. Check file status handling.

### What the checks miss

Compiler diagnostics do not measure readability. Fixed source columns and dialect rules constrain formatting.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
Run the existing compiler diagnostics.
Run the existing batch and file-processing tests.
Review paragraph control flow manually.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- GnuCOBOL manual: https://gnucobol.sourceforge.io/doc/gnucobol.html

Tool documentation was reviewed on 25 October 2026.
