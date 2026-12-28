# MATLAB

Candidate checks. Repository validation required.

## Select the tools

1. Check the project MATLAB release.
2. Keep the existing Code Analyzer configuration.
3. Define the CI failure conditions explicitly.

## Configure the checks

- codeIssues: Collect Code Analyzer findings. Setting: R2022b or later.
- checkcode with -cyc: Inspect cyclomatic complexity. Setting: Supported MATLAB release.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Separate data loading, computation, and plotting.
2. Check array dimensions and numerical behavior.
3. Keep workspace side effects explicit.

### What the checks miss

codeIssues does not measure cyclomatic complexity. Use checkcode for that metric. Neither check proves function responsibility.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
issues = codeIssues('file.m');
checkcode('file.m', '-cyc');
% Run the existing MATLAB tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- MathWorks: codeIssues: https://www.mathworks.com/help/matlab/ref/codeissues.html
- MathWorks: checkcode: https://www.mathworks.com/help/matlab/ref/checkcode.html

Tool documentation was reviewed on 25 October 2026.
