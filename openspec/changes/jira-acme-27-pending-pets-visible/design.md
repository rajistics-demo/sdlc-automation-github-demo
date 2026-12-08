# Design

## Context

The petstore catalog search function (`app/petstore_app/catalog.py`) currently uses a conditional check `if normalized_status and normalized_status != pet.status:` to filter pets by status. This logic has a vulnerability: when `status=""` is passed, `normalized_status` becomes an empty string (falsy), causing the entire status filter to be skipped. This means all pets (including pending ones) would be returned instead of just available pets.

The product rules clearly state:
- Default pet search returns only available pets
- Pending pets can be shown only when explicitly requested and cannot be adopted

The backend adoption validation (`app/petstore_app/adoptions.py`) correctly validates pet availability, so customers cannot complete adoptions of pending pets. However, they can see pending pets in the catalog when the status filter is bypassed, causing confusion.

## Decision

- Change the status filter logic from `if normalized_status and normalized_status != pet.status:` to `if normalized_status != pet.status:`
- This ensures the status parameter is always applied (defaulting to "available" per the function signature)
- Empty string inputs will be normalized and compared against the default "available" value
- Add a regression test that explicitly checks `search_pets(status="")` returns only available pets

## Risks

- **Low**: The change is minimal and highly targeted
- **Mitigation**: Existing tests verify default behavior, explicit status searches, and adoption validation continue working
- **Validation**: Run all catalog and adoption tests to confirm no regressions

## Validation Plan

1. Add regression test for empty string status bypass: `test_search_pets_empty_status_returns_only_available`
2. Run focused catalog tests: `python3 -m pytest -q app/tests/test_pet_catalog.py`
3. Run all backend tests: `python3 -m pytest -q app/tests/`
4. Verify pending pet (Nova, pet-103) never appears in default or empty-status searches
5. Verify explicit `status="pending"` searches still work for operations use cases
