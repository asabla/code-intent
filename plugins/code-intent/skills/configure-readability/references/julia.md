# Julia

Candidate checks. Repository validation required.

## Select the tools

1. Keep the project formatter configuration.
2. Use the pinned Julia project environment.
3. Check formatter API behavior before adding a CI task.

## Configure the checks

- JuliaFormatter: Apply the configured Julia layout. Setting: Project style.
- Project tests: Check existing numerical and functional behavior. Setting: Pinned project environment.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Separate numerical stages into named operations.
2. Check mutation and broadcasting.
3. Check dispatch and array-shape assumptions.

### What the checks miss

A formatter does not check function responsibility. A formatting API may modify files unless configured otherwise.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
Run the existing formatter verification task.
Run the project tests in the pinned environment.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- JuliaFormatter source and documentation: https://github.com/JuliaEditorSupport/JuliaFormatter.jl
- JuliaFormatter overwrite option: https://github.com/JuliaEditorSupport/JuliaFormatter.jl/blob/main/docs/src/file_options.md

Tool documentation was reviewed on 25 October 2026.
