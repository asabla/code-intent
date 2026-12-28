# Perl

Candidate checks. Repository validation required.

## Select the tools

1. Keep the project Perl::Tidy profile.
2. Select the required Perl::Critic policies.
3. Set an explicit complexity threshold.

## Configure the checks

- Perl::Tidy: Apply the configured Perl layout. Setting: Project profile.
- ProhibitExcessComplexity: Check subroutine McCabe complexity. Setting: Configured max_mccabe.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Check subroutine responsibilities.
2. Check context-sensitive expressions.
3. Keep side effects and regular-expression stages clear.

### What the checks miss

The complexity policy is a heuristic. It does not establish group purpose or preserve Perl context automatically.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
Run the existing Perl::Tidy comparison task.
Run the selected Perl::Critic policies.
Run the existing Perl tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- Perl::Tidy documentation: https://metacpan.org/pod/Perl::Tidy
- Perl::Critic: complexity policy: https://metacpan.org/pod/Perl::Critic::Policy::Subroutines::ProhibitExcessComplexity

Tool documentation was reviewed on 25 October 2026.
