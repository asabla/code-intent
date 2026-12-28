# C# / .NET

Candidate checks. Example limits are project policy.

## Select the tools

1. Use .editorconfig for format settings.
2. Enable the required SDK diagnostics during the build.
3. Add StyleCop.Analyzers only if the repository needs its rules.
4. Pin each added analyzer package.

## Configure the checks

- CA1502: Check cyclomatic complexity. Setting: 15 maximum, example only.
- SA1502: Report elements written on one line. Setting: Documented exceptions apply.
- SA1513: Require a blank line after applicable closing braces. Setting: Enabled if StyleCop is selected.
- Enable CA1502 explicitly.
- Set its threshold through the metrics configuration.
- Review the effective diagnostics after an analyzer package changes.
- Do not treat the example values as research findings.

## Review the code

1. Check LINQ expressions for separate operations.
2. Check deferred execution after each structural change.
3. Check asynchronous operations.
4. Check disposal scope.

### What the checks miss

This configuration has no statement-count check. CA1502 does not measure cognitive complexity. SA1513 does not identify every intent boundary.

## Alternative

Start with the SDK and existing analyzers. Add another analyzer only if a required check is missing.

## Configuration

Install StyleCop.Analyzers before enabling SA diagnostics. Add the metrics file as AdditionalFiles. Keep stricter existing limits.

### .editorconfig

```ini
[*.cs]
dotnet_diagnostic.CA1502.severity = error
dotnet_diagnostic.SA1502.severity = error
dotnet_diagnostic.SA1513.severity = error
```

### CodeMetricsConfig.txt

```text
CA1502: 15
```

### Project file

```xml
<ItemGroup>
  <AdditionalFiles Include="CodeMetricsConfig.txt" />
</ItemGroup>
```

## Check commands

```text
dotnet format --verify-no-changes
dotnet build -warnaserror
dotnet test
```
Use the pinned SDK and the intended solution. Restore the analyzer packages before the checks. Keep the existing build and test options.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- Microsoft: dotnet format: https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-format
- Microsoft: CA1502: https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca1502
- Microsoft: metric configuration: https://learn.microsoft.com/en-us/visualstudio/code-quality/how-to-generate-code-metrics-data?view=visualstudio
- StyleCop: SA1502: https://github.com/DotNetAnalyzers/StyleCopAnalyzers/blob/master/documentation/SA1502.md
- StyleCop: SA1513: https://github.com/DotNetAnalyzers/StyleCopAnalyzers/blob/master/documentation/SA1513.md

Tool documentation was reviewed on 25 October 2026.
