# Go

The original Go guide proposes the following limits. Keep stricter local settings.

## Select the tools

1. Keep gofumpt and goimports.
2. Use the pinned golangci-lint version.

## Configure the checks

- wsl_v5: Check supported statement spacing. Setting: Default checks plus after-block.
- funlen: Check function size. Setting: 40 statements maximum.
- Cyclomatic complexity: Check independent control-flow paths. Setting: 15 maximum.
- Cognitive complexity: Check control flow and nesting. Setting: 20 maximum.
- Disable the physical-line limit in funlen.
- Keep an operation next to its error check.
- Check that the pinned tool versions support each setting.

## Review the code

1. Check that each group has one purpose.
2. Check each function for separate responsibilities.
3. Reject helpers that exist only to reduce a metric.

### What the checks miss

The spacing rules check supported code patterns. A reviewer must check the purpose of each group.

## Alternative

This policy comes from the supplied Go document. Use compatible existing checks if the pinned tools cannot support a setting.

## Configuration

Apply the checks above within the agreed scope. Check the configuration schema for the pinned golangci-lint version.

## Check commands

```text
Run the existing local quality command.
Run the relevant Go tests.
Run the same checks in CI.
```
The command names depend on the repository. The formatter, linter, and tests must use the pinned versions.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- Original Go instructions: https://asabla.github.io/code-intent/prompts/go-specific.md

Tool documentation was reviewed on 25 October 2026.
