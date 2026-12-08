# Design: Fix Pending Pets Catalog Filter

## Context

The bug is in `app/petstore_app/catalog.py` at line 50:

```python
if normalized_status and normalized_status != pet.status:
    continue
```

When `status=""` (empty string) is passed to `search_pets()`, the condition `if normalized_status and ...` evaluates to `False` because empty strings are falsy in Python. This causes the status filter to be skipped entirely, allowing pending pets (like Nova, pet-103) to appear in results.

Evidence:
- Wiki: `docs/wiki/petstore-catalog-availability.md` defines the requirement that default searches must show only available pets
- Log: `docs/logs/pending-pet-visible.ndjson` documents error code `PENDING_PET_VISIBLE` for this regression
- Current code: `catalog.py` has the default parameter `status: str = "available"` but the filter logic can be bypassed

## Decision

Replace the truthy check with direct comparison to properly enforce status filtering:

```python
# Current (buggy):
if normalized_status and normalized_status != pet.status:
    continue

# Fixed:
if normalized_status != pet.status:
    continue
```

This ensures:
1. When `status="available"` (default), only available pets match
2. When `status="pending"`, only pending pets match
3. When `status=""` is explicitly passed, the filter still applies (empty != "available" and empty != "pending", so no pets match)

Alternative considered: Validate that status is never empty with `if not normalized_status: raise ValueError`. However, this would be a breaking change if any code relies on empty status. The simpler fix maintains the function signature while correcting the logic.

Implementation files:
- Modified: `app/petstore_app/catalog.py` (line 50)
- Modified: `app/tests/test_pet_catalog.py` (add regression tests)

## Risks

- Low: The fix is a one-line change that removes a truthy check
- Existing tests verify that explicit status queries continue to work
- New tests will catch any regression of this bug

## Validation Plan

- Run existing tests: `python3 -m pytest -q app/tests/test_pet_catalog.py`
- Run all tests: `python3 -m pytest -q`
- Verify the fix prevents the specific bug scenario (empty status bypassing filter)
- Verify new regression tests fail on original code and pass after fix
