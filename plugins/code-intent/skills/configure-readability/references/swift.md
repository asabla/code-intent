# Swift

Candidate checks. Repository validation required.

## Select the tools

1. Keep the existing Swift formatter.
2. Pin the toolchain and analyzer versions.
3. Select only the missing rules.

## Configure the checks

- swift-format lint: Check the configured layout. Setting: Use strict lint failure.
- SwiftLint cyclomatic_complexity: Check control-flow complexity. Setting: Repository threshold.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Check async and actor boundaries.
2. Check closure responsibilities.
3. Check resource and object lifetime.

### What the checks miss

The complexity rule does not prove responsibility. Physical function-body length can penalize useful blank lines and comments.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
swift-format lint --strict --recursive Sources
# Run the selected SwiftLint checks.
swift test
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- Swift project: swift-format: https://github.com/swiftlang/swift-format
- SwiftLint: cyclomatic complexity: https://realm.github.io/SwiftLint/cyclomatic_complexity.html

Tool documentation was reviewed on 25 October 2026.
