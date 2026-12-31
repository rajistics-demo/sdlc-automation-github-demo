# Design

## Context

The `search_pets()` function in `app/petstore_app/catalog.py` has a status filter with a default value of `"available"`. However, the filter condition uses `if normalized_status and normalized_status != pet.status:`, which means:

1. If `normalized_status` is empty after `.strip().lower()`, the condition becomes falsy
2. The status filter is then skipped entirely
3. All pets (including pending ones) are returned

This matches the error log evidence in `docs/logs/pending-pet-visible.ndjson` which shows Nova (pet-103, status="pending") appearing in available-pets searches.

## Decision

- Change the status filter condition from `if normalized_status and normalized_status != pet.status:` to `if normalized_status != pet.status:`
- This ensures the status filter is always applied when a status value exists (including the default)
- Keep the default parameter value as `status: str = "available"` unchanged
- No changes to the status normalization logic (`.strip().lower()`)
- Add regression tests for both default searches and explicit pending searches

## Risks

- **Breaking existing behavior**: The change enforces stricter status filtering. Mitigation: This is the intended behavior per product requirements; existing tests should validate no breaking changes.
- **Empty status edge case**: If callers explicitly pass `status=""`, they would previously get all pets; now they get none. Mitigation: This is correct behavior - an empty status should not bypass the filter.
- **Performance**: No performance impact - same comparison logic, just without the extra boolean check.

## Validation Plan

- Run existing catalog tests: `python3 -m pytest -q app/tests/test_pet_catalog.py`
- Add new test: `test_default_search_excludes_pending_pets()` - verify Nova (pet-103) is not in default results
- Add new test: `test_species_filter_respects_default_status()` - verify searching for dogs excludes Nova
- Run full test suite: `python3 -m pytest -q`
- Verify the fix addresses the PENDING_PET_VISIBLE error log scenario
