# Petstore Catalog Search for Demo Operators

This document describes the catalog search functionality in the Petstore demo application and provides guidance for operators running demonstrations.

## Overview

The Petstore catalog search function (`search_pets()`) allows filtering pets by various criteria including name, species, status, and tags. This is the core search functionality used throughout the application to display pets to customers.

## Working Request Example

Here's a complete working example showing how to use the catalog search:

```python
from petstore_app.catalog import search_pets

# Search for all available dogs
results = search_pets(species="dog")

# Display results
for pet in results:
    print(f"{pet.name} ({pet.species})")
    print(f"  Status: {pet.status}")
    print(f"  Age: {pet.age_months} months")
    print(f"  Adoption fee: ${pet.adoption_fee_cents / 100:.2f}")
    print(f"  Tags: {', '.join(pet.tags)}")
```

**Expected output with current data:**
```
Scout (dog)
  Status: available
  Age: 28 months
  Adoption fee: $125.00
  Tags: active, family
```

## Search Parameters

The `search_pets()` function accepts the following parameters:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | `str` | `""` | Text to match against pet names (case-insensitive substring match) |
| `species` | `str \| None` | `None` | Filter by species (exact match, case-insensitive) |
| `status` | `str` | `"available"` | Filter by status (exact match, case-insensitive) |
| `tag` | `str \| None` | `None` | Filter by tag (exact match within pet's tags, case-insensitive) |
| `max_results` | `int` | `10` | Maximum number of results to return (must be between 1 and 50) |

## Default Behavior

**Important:** By default, `search_pets()` returns only pets with `status="available"`. This is a critical product rule to ensure customers don't see pets that are pending adoption or otherwise unavailable.

## Sample Queries

### All Available Pets (Default)
```python
results = search_pets()
# Returns: Mochi, Scout, Pip (all available pets)
```

### Search by Species
```python
results = search_pets(species="cat")
# Returns: Mochi
```

### Search by Tag
```python
results = search_pets(tag="indoor")
# Returns: Mochi, Pip (both have "indoor" tag)
```

### Search Pending Pets (Explicit Request)
```python
results = search_pets(status="pending")
# Returns: Nova (the only pending pet)
```

### Combined Filters
```python
results = search_pets(species="dog", tag="active")
# Returns: Scout (available dog with "active" tag)
```

## What to Check When Results Are Empty

If a search returns an empty result (`[]`), operators should verify the following conditions in order:

### 1. Status Filter (Most Common)
**Check:** Did you accidentally filter for the wrong status?

Remember that the **default status is "available"**. If you're looking for a pending pet without explicitly setting `status="pending"`, you'll get no results.

```python
# This returns empty if the pet is pending:
search_pets(species="dog", query="Nova")  # Returns: []

# You must explicitly request pending pets:
search_pets(species="dog", query="Nova", status="pending")  # Returns: [Nova]
```

### 2. Species Match (Exact, Case-Insensitive)
**Check:** Is the species spelled correctly?

The species must match exactly (after normalization). Typos or partial matches won't work.

```python
search_pets(species="bird")     # Returns: [] (no birds in catalog)
search_pets(species="dogs")     # Returns: [] (should be "dog", not "dogs")
search_pets(species="dog")      # Returns: [Scout] (correct)
```

### 3. Tag Match (Exact, Case-Insensitive)
**Check:** Is the tag name exact?

Tags must match exactly (not substring). A pet with tag "indoor" won't match a search for "door".

```python
search_pets(tag="door")         # Returns: [] (no exact match)
search_pets(tag="indoor")       # Returns: [Mochi, Pip] (exact match)
```

### 4. Query String (Substring, Case-Insensitive)
**Check:** Is the query text actually in the pet's name?

The query performs a substring match on pet names. Verify the text appears in the name.

```python
search_pets(query="Max")        # Returns: [] (no pet name contains "Max")
search_pets(query="Moc")        # Returns: [Mochi] (substring match)
```

### 5. Max Results Limit
**Check:** Are you limiting results too strictly?

If `max_results=1` and multiple pets match, you'll only see the first one.

```python
search_pets(tag="indoor", max_results=1)   # Returns: [Mochi] (only first result)
search_pets(tag="indoor", max_results=10)  # Returns: [Mochi, Pip] (all matches)
```

### 6. Data Availability
**Check:** Does the data you're searching for exist in the catalog?

Review the current catalog data in `app/petstore_app/catalog.py`. The demo catalog contains only four pets:
- Mochi (cat, available)
- Scout (dog, available)  
- Pip (rabbit, available)
- Nova (dog, pending)

## Troubleshooting Quick Reference

| Symptom | Most Likely Cause | Solution |
|---------|-------------------|----------|
| No results when searching for a specific pet by name | Pet might be pending | Add `status="pending"` |
| Search returns fewer pets than expected | Default status filter is "available" | Explicitly set `status=""` or `status="pending"` |
| Species search returns empty | Typo or plural form used | Use exact singular species name: "dog", "cat", "rabbit" |
| Tag search returns empty | Tag name doesn't match exactly | Check spelling against catalog data: "calm", "indoor", "active", "family", "quiet", "training" |
| Query search returns empty | Text not in any pet name | Verify substring exists in: Mochi, Scout, Pip, or Nova |

## Validation

You can verify the search function behavior by running the test suite:

```bash
python3 -m pytest app/tests/test_pet_catalog.py -v
```

All tests should pass, confirming:
- Species and status filtering works correctly
- Pending pets can be found when explicitly requested
- Tag filtering works correctly
- Max results validation is enforced

## References

- **Source code:** `app/petstore_app/catalog.py`
- **Test suite:** `app/tests/test_pet_catalog.py`
- **Product rules:** `docs/repo-memory/petstore-intelligence.md`
