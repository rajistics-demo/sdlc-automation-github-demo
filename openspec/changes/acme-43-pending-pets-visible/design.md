# Design

## Context

The Petstore catalog has these product rules:
- Default pet search returns only available pets
- Pending pets can be shown only when explicitly requested and cannot be adopted

The `search_pets` function in `app/petstore_app/catalog.py` has a `status` parameter with a default value of `"available"`. Line 50 contains the status filter logic:

```python
if normalized_status and normalized_status != pet.status:
    continue
```

The bug: When `status=""` is passed, the condition `if "" and ...` evaluates to `False`, bypassing the entire status filter. This allows pending pets (like Nova, pet-103) to appear in search results that should only show available pets.

## Decision

- Change line 50 from `if normalized_status and normalized_status != pet.status:` to `if normalized_status != pet.status:`
- Remove the truthiness check (`and` condition) that causes empty strings to skip the filter
- Since `status` has a default value of `"available"`, `normalized_status` will always be a valid string
- Add regression tests for default behavior and empty status string handling

## Risks

- **Low Risk**: One-line logic fix that makes code match documented behavior
- **Mitigation**: Added regression tests; existing explicit-status tests continue to pass
- **Validation**: Run full test suite before PR

## Validation Plan

```bash
# Run catalog-specific tests
python3 -m pytest -q app/tests/test_pet_catalog.py

# Run full test suite
python3 -m pytest -q
```
