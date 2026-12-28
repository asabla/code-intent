# Delphi / Object Pascal

Candidate checks. Repository validation required.

## Select the tools

1. Identify the Delphi or Free Pascal dialect.
2. Select a formatter that accepts the project syntax.
3. Keep the compiler configuration.

## Configure the checks

- pasfmt: Format supported Delphi source files. Setting: Verify dialect support.
- Compiler diagnostics: Keep source and behavior checks. Setting: Existing build task.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Give each routine one operation.
2. Check object ownership and exception cleanup.
3. Check conditional compilation.

### What the checks miss

pasfmt targets Delphi. Verify support before using it with Free Pascal extensions. Formatting does not prove responsibility.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
Run the existing formatter comparison task.
Build with the pinned compiler.
Run the existing project tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- pasfmt: scope and usage: https://github.com/integrated-application-development/pasfmt

Tool documentation was reviewed on 25 October 2026.
