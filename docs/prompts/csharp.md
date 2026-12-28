# Source-code readability instructions

Apply these instructions to handwritten source code in this repository.
Implement the required changes.

## 1. Inspect the repository

1. Read the repository instructions.
2. Identify the languages in use.
3. Inspect the formatter configuration.
4. Inspect the linter and static-analysis configuration.
5. Identify the local quality command.
6. Inspect the CI configuration.
7. Review representative source files.
8. Run the existing checks to record the initial result.

## 2. Keep the existing behavior

1. Keep the program behavior unchanged.
2. Keep public interfaces unchanged.
3. Keep error handling unchanged.
4. Keep accessibility and security controls unchanged.
5. Exclude generated code from these changes.
6. Exclude vendored dependencies and third-party assets.

## 3. Organize the code

1. Keep each operation in one group.
2. Keep each operation next to its error check.
3. Separate unrelated groups with one blank line.
4. Give each function one clear responsibility.
5. If a function has separate responsibilities, extract a meaningful function for each responsibility.
6. Use a name that identifies the operation.
7. Do not create a helper only to satisfy a metric.
8. Use conventional multiline control flow.
9. Do not put independent statements on one line.
10. Keep variable scope narrow.
11. Keep related declarations together.
12. Divide a dense expression into named stages when this improves understanding.
13. Use comments to explain reasons, constraints, and non-obvious decisions.
14. Do not add comments that repeat the code.
15. Do not use blank lines or comments to conceal separate responsibilities.

## 4. Configure the checks

1. Keep the existing formatter for each language.
2. Add a tool only if an identified gap requires it.
3. Verify each added rule against the pinned tool version.
4. Pin added tools through the existing dependency mechanism.
5. Select only rules that the repository needs.
6. Resolve conflicts between the formatter and the linter.
7. Prefer statement counts to physical-line limits when the tools support them.
8. Explain each proposed threshold.
9. Keep existing stricter limits.
10. Run the same checks locally and in CI.
11. Do not hide findings with blanket exclusions.
12. Do not increase limits to hide findings.
13. Give each necessary exception a narrow scope.
14. Record the reason for each exception.

## 5. Apply the changes

1. Apply safe automatic fixes.
2. Review the changed code for correct group boundaries.
3. Review each changed function for one clear responsibility.
4. Check the diff for accidental behavior changes.
5. Check evaluation order.
6. Check resource lifetime.
7. Check accessibility after template or interface changes.

## 6. Verify the result

1. Run the relevant existing tests.
2. Run the complete readability checks.
3. Do not add tests only to check formatting.
4. If a structural change creates a meaningful behavior risk, add or update a behavioral test.
5. Review the final diff for artificial function splitting.

## 7. Report the result

1. List the rules that the tools enforce.
2. Describe the manual review of intent groups and function responsibilities.
3. List the checks and tests that passed.
4. List each remaining exception with its reason.

## Research and policy

The research summary is available at https://asabla.github.io/code-intent/#research.
Numeric thresholds and the exact blank-line policy are repository decisions.
Do not describe these choices as universal research findings.

## Terms

- Intent group: statements that perform one operation or make one decision.
- Responsibility: the operation that a function or method performs.
- Formatter: a tool that changes code layout according to fixed rules.
- Linter: a tool that reports source-code rule violations.
- CI: continuous integration, which runs repository checks automatically.

A tool can check layout and metrics.
A reviewer must check whether each group expresses its purpose.

# Language policy: C# / .NET

Policy status: Candidate checks. Example limits are project policy.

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

Check limits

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
