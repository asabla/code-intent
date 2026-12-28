# C

Candidate checks. Repository validation required.

## Select the tools

1. Keep the project .clang-format file.
2. Use the existing compilation database for clang-tidy.
3. Select only compatible checks.

## Configure the checks

- clang-format: Check layout against the project style. Setting: Existing .clang-format.
- readability-function-size: Check statement count and nesting. Setting: Set thresholds after a code review.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Check pointer ownership and cleanup paths.
2. Keep each operation with its error check.
3. Check macro expansion and evaluation order.

### What the checks miss

These tools do not identify intent groups. Macro expansion can affect size counts.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Add readability-function-size to the existing checks. Set StatementThreshold and NestingThreshold after you inspect representative functions.

## Check commands

```text
Run the existing clang-format verification task.
Run clang-tidy with the compilation database.
Run the existing C tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- LLVM: ClangFormat: https://clang.llvm.org/docs/ClangFormat.html
- LLVM: function-size check: https://clang.llvm.org/extra/clang-tidy/checks/readability/function-size.html

Tool documentation was reviewed on 25 October 2026.
