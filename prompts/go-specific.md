Improve and enforce the readability of handwritten Go code in this repository. Implement the changes; do not stop at recommendations.

Read the repository instructions and existing tool configuration first. Preserve program behavior, public interfaces, and error handling. Exclude generated code, vendored dependencies, and third-party assets.

Readability requirements

1. Organize functions into logical steps. Separate unrelated steps with one blank line. Keep directly related statements together, including an operation and its error check.

2. Use functions that express one clear responsibility. When a function mixes activities such as discovery, selection, preparation, persistence, and publication, extract meaningful functions with descriptive names.

3. Do not treat added blank lines as a substitute for clearer structure. Do not create trivial helpers solely to satisfy a metric.

4. Use normal multiline control flow. Do not compress multiple statements, branches, or operations onto one line.

5. Use comments to explain constraints, reasons, and non-obvious decisions. Prefer a named function over a comment that merely labels a large block. Do not add comments that repeat the code.

6. Keep related declarations together. Separate unrelated declarations. Keep variable scope narrow and avoid dense composite literals that conceal structure.

Automated enforcement

- Retain gofumpt and goimports.
- Enable wsl_v5 in golangci-lint. Start with its default checks and enable after-block. Keep an operation and its immediate error check together.
- Enable funlen with a production limit of 40 statements. Disable its physical-line limit so that useful blank lines and comments are not penalized.
- Enforce production cyclomatic complexity of at most 15 and cognitive complexity of at most 20.
- Use the repository’s pinned tool versions. Verify that the configuration is supported by those versions.
- Integrate the checks into the existing local quality command and CI.
- Do not enable every style rule indiscriminately. Resolve conflicts between the formatter and linter.
- Do not use blanket exclusions, increase limits to hide findings, or add unexplained suppressions. Any necessary exception must be narrow and justified.

Execution and acceptance

Inspect representative files before applying automatic fixes. Apply safe formatting fixes, then manually review logical grouping and function responsibilities.

Run the relevant existing tests and the complete readability checks. Do not add tests that only assert formatting. Add or update behavioral tests only when a structural change introduces a meaningful risk.

Before completion, review the diff for accidental behavior changes and artificial function splitting. Report the rules added, the checks run, and any remaining exceptions. Clearly distinguish automated enforcement from the manual review of intent.
