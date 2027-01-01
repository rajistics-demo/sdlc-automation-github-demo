# Design

## Context

The `search_pets` function in `app/petstore_app/catalog.py` accepts a `status` parameter with a default of `"available"`. The current implementation normalizes the status by stripping whitespace and converting to lowercase, then uses it in a conditional filter. When the normalized status is empty (falsy), the filter is skipped entirely, allowing all pets regardless of status to pass through.

The product rule states that default searches return only available pets, and pending pets should appear only when explicitly requested.

## Decision

- Normalize empty or whitespace-only status values to `"available"` after stripping
- Apply this normalization before the filtering logic
- Use a simple condition: `if not normalized_status: normalized_status = "available"`
- This preserves explicit status="pending" searches while fixing the blank-status case

## Implementation Location

File: `app/petstore_app/catalog.py`, function `search_pets`, after line 41 where status is normalized.

## Risks

- **Minimal risk**: The change is a single conditional normalization that only affects empty/whitespace status inputs
- **Backward compatibility**: Existing callers with explicit non-empty status values are unaffected
- **Mitigation**: Add focused regression tests to verify the fix and prevent regression

## Validation Plan

- Add test: `test_search_pets_treats_empty_status_as_available` - verify status="" returns only available pets
- Add test: `test_search_pets_treats_whitespace_status_as_available` - verify status="  " returns only available pets
- Run existing test: `test_search_pets_can_find_pending_pets_when_requested` - verify staff searches still work
- Run full test suite: `python3 -m pytest -q app/tests/test_pet_catalog.py`
