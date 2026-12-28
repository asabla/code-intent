# SQL and query dialects

Candidate checks. Repository validation required.

## Select the tools

1. Set the actual SQL dialect.
2. Set the templater when the project uses templates.
3. Keep the existing query tests.

## Configure the checks

- SQLFluff layout rules: Check the configured query layout. Setting: Select compatible rules.
- Dialect and template parsing: Check supported source syntax. Setting: Match the database and build system.
- Assess the settings on representative files.
- Keep stricter existing limits.

## Review the code

1. Give each query stage a clear purpose.
2. Check join cardinality and NULL behavior.
3. Check aggregation and row-order assumptions.

### What the checks miss

SQL layout rules do not prove query equivalence. A function statement limit does not transfer directly to a query.

## Alternative

Use the established project tools when they cover the required checks. Record any remaining manual checks.

## Configuration

Use the installed version documentation before you change the configuration. Keep the repository build settings.

## Check commands

```text
sqlfluff lint path/to/queries
# Run the existing query and database tests.
```
Use the pinned tool versions. Make the selected checks part of the existing local and CI quality task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- SQLFluff rules: https://docs.sqlfluff.com/en/stable/reference/rules/
- SQLFluff dialects: https://docs.sqlfluff.com/en/stable/reference/dialects/

Tool documentation was reviewed on 25 October 2026.
