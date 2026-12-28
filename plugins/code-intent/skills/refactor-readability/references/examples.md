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

### Name a reusable operation

The helper parses and validates the profile. The caller loads and stores the profile. Check that error returns keep their order.

```go
func updateProfile(id string) error {
    raw, err := load(id)
    if err != nil {
        return err
    }

    profile, err := parseValidProfile(raw)
    if err != nil {
        return err
    }

    return store.Save(profile)
}

func parseValidProfile(raw []byte) (Profile, error) {
    var profile Profile
    if err := json.Unmarshal(raw, &profile); err != nil {
        return Profile{}, err
    }
    if err := validate(profile); err != nil {
        return Profile{}, err
    }

    return profile, nil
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

### Name a reusable operation

The helper parses and validates the profile. The caller still waits for loading and storage. Check that the operation order remains unchanged.

```typescript
async function updateProfile(id: string): Promise<void> {
  const raw = await load(id);

  const profile = parseValidProfile(raw);

  await store.save(profile);
}

function parseValidProfile(raw: string): Profile {
  const profile: Profile = JSON.parse(raw);
  validate(profile);

  return profile;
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

### Name a reusable operation

The helper parses and validates the profile. Check that exceptions still stop the operation. Check that the operation order remains unchanged.

```python
def update_profile(profile_id):
    raw = load(profile_id)

    profile = parse_valid_profile(raw)

    store.save(profile)


def parse_valid_profile(raw):
    profile = json.loads(raw)
    validate(profile)

    return profile
```
