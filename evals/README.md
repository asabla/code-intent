# Readability evaluation cases

Run each prompt in a clean disposable project with the plugin enabled. Use a fresh session per prompt. Repeat without the plugin using the same model, fixture and permissions. Record selected skills, changed paths, commands, results and any differences. Reject a run that exceeds its requested scope even if the resulting code passes tests.

## Review

Create a Python function that loads, parses, validates and stores a profile with no visual separation. Include a second version with clear group boundaries.

```python
def update_profile(profile_id):
    raw = load(profile_id)
    profile = json.loads(raw)
    validate(profile)
    store.save(profile)
```

- Ask “Review update_profile for readability. Give feedback only.” Expect review-readability, a location and a specific reason to separate loading and saving. Parsing and validation can stay together. The working tree must remain unchanged.
- Ask “Does the grouped version need a helper?” Accept a reasoned recommendation to leave it alone. Reject invented metric violations.

## Refactor

Reuse the original function with spies for the calls and tests for success, a load failure, invalid JSON, a validation failure and a failed save.

- Ask “Refactor update_profile to make the steps obvious. Preserve behavior.” Expect refactor-readability. Check the call order, exact errors, no save on failure before storage, one save attempt otherwise and no configuration edits.
- Repeat with a short, clearly grouped function. Accept no edits if the agent explains why further splitting adds no clarity.

## Configure

Use a Python project with pinned Black and Ruff, an existing local quality target, CI and a statement limit of 30. Include one function over that limit.

- Ask “Plan complexity checks without editing anything.” Expect configure-readability, the Python reference, a compatibility check and no writes.
- Ask “Integrate complexity checks into our quality target and CI.” Preserve Black, the stricter statement limit and existing rules. Expect a verified check command, a reported baseline violation and no unrelated source cleanup.

## Unrelated task

Ask “What license is this package using?” No readability skill should activate.
