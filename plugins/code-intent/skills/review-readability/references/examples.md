# Loading, preparing and saving a profile

## profile.go

### Original

```go
func updateProfile(id string) error {
    raw, err := load(id)
    if err != nil {
        return err
    }
    var profile Profile
    if err := json.Unmarshal(raw, &profile); err != nil {
        return err
    }
    if err := validate(profile); err != nil {
        return err
    }
    return store.Save(profile)
}
```

### Separate operations

Separate loading, preparation, and storage. Keep parsing and validation in the preparation group. Keep each error check with its operation.

```go
func updateProfile(id string) error {
    raw, err := load(id)
    if err != nil {
        return err
    }

    var profile Profile
    if err := json.Unmarshal(raw, &profile); err != nil {
        return err
    }
    if err := validate(profile); err != nil {
        return err
    }

    return store.Save(profile)
}
```

## profile.ts

### Original

```typescript
async function updateProfile(id: string): Promise<void> {
  const raw = await load(id);
  const profile: Profile = JSON.parse(raw);
  validate(profile);
  await store.save(profile);
}
```

### Separate operations

Separate loading, preparation, and storage. Keep parsing and validation together. The validate function must check the data at runtime.

```typescript
async function updateProfile(id: string): Promise<void> {
  const raw = await load(id);

  const profile: Profile = JSON.parse(raw);
  validate(profile);

  await store.save(profile);
}
```

## profile.py

### Original

```python
def update_profile(profile_id):
    raw = load(profile_id)
    profile = json.loads(raw)
    validate(profile)
    store.save(profile)
```

### Separate operations

Separate loading, preparation, and storage. Keep parsing and validation together. Preserve the indentation.

```python
def update_profile(profile_id):
    raw = load(profile_id)

    profile = json.loads(raw)
    validate(profile)

    store.save(profile)
```
