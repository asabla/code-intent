# Visual Basic .NET

Candidate checks. Repository validation required.

## Select the tools

1. Use the existing .editorconfig.
2. Enable the selected SDK diagnostics explicitly.
3. Keep the pinned SDK.

## Configure the checks

- dotnet format: Check the configured layout. Setting: Existing .editorconfig.
- CA1502: Check cyclomatic complexity. Setting: Explicit repository threshold.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Check each method for separate responsibilities.
2. Check deferred LINQ execution.
3. Check disposal scope and exception flow.

### What the checks miss

CA1502 supports Visual Basic. It does not check blank-line intent or method statement count. C# StyleCop rules do not apply here.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

### .editorconfig fragment

```ini
[*.vb]
dotnet_diagnostic.CA1502.severity = error
```

## Check commands

```text
dotnet format --verify-no-changes
dotnet build -warnaserror
dotnet test
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- Microsoft: dotnet format: https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-format
- Microsoft: CA1502 language support: https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca1502

Tool documentation was reviewed on 25 October 2026.
