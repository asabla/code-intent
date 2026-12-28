# Rust

Candidate checks. Repository validation required.

## Select the tools

1. Keep the pinned Rust toolchain.
2. Select Clippy checks through the existing project policy.

## Configure the checks

- cargo fmt: Check the standard Rust layout. Setting: Pinned toolchain.
- Clippy: Report selected source-code problems. Setting: Existing lint policy.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Check ownership and borrowing after extraction.
2. Check error propagation and resource lifetime.
3. Keep each match or async stage focused.

### What the checks miss

Formatting and Clippy do not prove intent grouping. Do not replace responsibility review with a physical-line limit.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
cargo fmt --check
cargo clippy --all-targets -- -D warnings
cargo test
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- Rust Book: development tools: https://doc.rust-lang.org/book/appendix-04-useful-development-tools.html

Tool documentation was reviewed on 25 October 2026.
