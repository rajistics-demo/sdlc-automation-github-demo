# Design

## Context

The Petstore catalog search function accepts a `status` parameter that defaults to `"available"`. The function is intended to filter pets by status, but the current implementation has a bug: when an empty string is passed as the status parameter, the filter is bypassed entirely due to Python's truthiness evaluation.

Current code (line 50-51 of catalog.py):
```python
if normalized_status and normalized_status != pet.status:
    continue
```

When `normalized_status` is an empty string, the condition `if normalized_status` evaluates to `False`, causing the entire status filter to be skipped. This allows pending pets to appear in results, violating the product rule that the default catalog experience must show only available pets.

The bug is documented in:
- Wiki: `docs/wiki/petstore-catalog-availability.md` - defines the availability rules
- Logs: `docs/logs/pending-pet-visible.ndjson` - shows PENDING_PET_VISIBLE error evidence
- Implementation map: Identifies this as a known "Pending Pet Visible In Available Catalog" bug pattern

## Decision

- Normalize empty status strings to the default "available" value at the start of the function
- This ensures the status filter always applies, regardless of whether the caller passes `""`, omits the parameter, or explicitly passes `"available"`
- The fix is minimal - one line change to handle empty string before the normalization step
- Preserve all existing explicit status filter behavior (e.g., `status="pending"` continues to work)

## Risks

- **Backwards compatibility**: If any code depends on `status=""` returning all pets, this is a breaking change. However, this behavior is documented as a bug, not a feature, so the risk is low.
- **Mitigation**: The existing test suite verifies correct behavior. We'll add an explicit regression test for empty status strings.

## Validation Plan

- Add regression test: `test_search_pets_with_empty_status_filters_to_available`
- Run existing catalog tests: `python3 -m pytest -q app/tests/test_pet_catalog.py`
- Verify the PENDING_PET_VISIBLE scenario is resolved with manual testing
