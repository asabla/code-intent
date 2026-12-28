---
name: configure-readability
license: MIT
description: Set up or tune readability checks in a repository, including formatters, linters, complexity limits and local or CI quality commands. Use when asked to configure or plan checks. Keep implementation changes to application code separate.
---

# Configure readability checks

Determine whether the request is a plan or an implementation. For a plan, inspect and recommend without changing files. For implementation, keep changes within the requested languages and tooling scope.

## Inspect the project

Read repository instructions, manifests, lockfiles, editor settings, formatter and linter configuration, task runners and CI. Identify the owning package and relevant language versions. Check what already runs locally and in CI. Record the baseline on representative handwritten code when possible. Keep generated and vendored files outside the proposed checks.

For a new repository, agree on the conventions, choose one formatter per file type and use a representative example to demonstrate the policy. For existing code, preserve stricter limits, respect local exceptions and separate pre-existing failures from regressions.

## Choose checks

Read only the references for languages in scope. For a mixed project, map checks to each package. Use the existing project tools and official documentation for any language or version the references do not cover.

- [C](references/c.md)
- [C++](references/cpp.md)
- [C# / .NET](references/csharp.md)
- [COBOL](references/cobol.md)
- [Delphi / Object Pascal](references/delphi.md)
- [Fortran](references/fortran.md)
- [Go](references/go.md)
- [HTML / CSS](references/html.md)
- [Java](references/java.md)
- [JavaScript / TypeScript](references/typescript.md)
- [Julia](references/julia.md)
- [MATLAB](references/matlab.md)
- [Perl](references/perl.md)
- [PHP](references/php.md)
- [Python](references/python.md)
- [R](references/r.md)
- [Rust](references/rust.md)
- [Scratch](references/scratch.md)
- [SQL and dialects](references/sql.md)
- [Swift](references/swift.md)
- [Visual Basic .NET](references/visual-basic.md)

Treat the examples as candidates. Verify every rule and configuration key against the pinned version and its schema. Resolve formatter conflicts and avoid duplicate tools. Add a dependency only for an identified gap and pin it through the project's normal mechanism.

Prefer statement counts over physical lines where supported. Explain each proposed threshold with a representative example. Metrics flag code for review. A person still checks whether each group expresses one intent and each function has one responsibility.

## Implement and verify

- Merge minimal settings into the existing configuration. Preserve unrelated rules. Keep the same checks available locally and in CI when both are in scope. Avoid mass fixes, blanket exclusions and increases to hide findings.
- Run configuration validation and the quality command. Where practical, test a small compliant example and a violation outside tracked source. Check whether each new rule reports the expected result. Run relevant project tests and review the diff.
- Report the tool versions, rules, rationale, changed files, commands and results. Identify remaining manual checks and narrow exceptions. If a rule is unavailable, state the gap and a compatible alternative. Flag failures that need a separate refactor.
