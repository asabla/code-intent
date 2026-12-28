# C++

Candidate checks. Repository validation required.

## Select the tools

1. Keep the existing formatter and compiler settings.
2. Pin each added tool.
3. Verify support for the repository dialect.

## Configure the checks

- clang-format: Check project layout. Setting: Existing style.
- readability-function-size: Check statement count and nesting. Setting: Repository limits.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Give each function one logical operation.
2. Check object lifetime after extraction.
3. Check template and lambda responsibilities.

### What the checks miss

A size check cannot establish responsibility. C++ Core Guidelines F.2 is design guidance, not an experimental size limit.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
Run the existing formatter check.
Run the selected clang-tidy checks.
Run the existing C++ tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- LLVM: ClangFormat: https://clang.llvm.org/docs/ClangFormat.html
- LLVM: function-size check: https://clang.llvm.org/extra/clang-tidy/checks/readability/function-size.html
- C++ Core Guidelines F.2: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#f2-a-function-should-perform-a-single-logical-operation

Tool documentation was reviewed on 25 October 2026.
