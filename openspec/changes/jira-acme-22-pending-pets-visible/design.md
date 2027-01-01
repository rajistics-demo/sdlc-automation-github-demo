# Design: Fix Empty Status Filter Bug

## Context

The `search_pets` function in `app/petstore_app/catalog.py` has a bug at line 50:

```python
if normalized_status and normalized_status != pet.status:
    continue
```

When `status=""` is passed, `normalized_status` becomes an empty string after `strip().lower()`. Since an empty string is falsy in Python, the condition `if normalized_status and ...` evaluates to `False`, causing the status filter to be skipped entirely. This allows pending pets to appear in results.

The product rule states: "Default pet search returns only available pets. Pending pets can be shown only when explicitly requested and cannot be adopted."

## Decision

Change line 50 from:
```python
if normalized_status and normalized_status != pet.status:
```

To:
```python
if normalized_status != pet.status:
```

This ensures the status filter is always applied. Since the function parameter has a default of `status: str = "available"`, the normalized_status will always have a valid value to filter against, even when the caller passes an empty string (which will be treated as not matching any pet status).

## Files Changed

- `app/petstore_app/catalog.py` - Fix the status filter condition (line 50)
- `app/tests/test_pet_catalog.py` - Add regression test for empty status parameter

## Alternative Considered

We could normalize empty strings to "available" at the top of the function:
```python
normalized_status = status.strip().lower() if status else "available"
```

This was rejected because:
1. The simpler fix of removing the falsy check is more direct
2. The current parameter default already provides "available" as the expected value
3. Explicitly passing `status=""` should ideally fail the filter (no pets have empty status)

## Testing Strategy

1. Add a new test that verifies `search_pets(status="")` excludes pending pets
2. Verify existing tests still pass (default behavior, explicit status filters)
3. Run full test suite to ensure no regressions

## Edge Cases Handled

- Empty string status: Now properly filtered (no matches expected since no pet has "" as status)
- Default status (no parameter): Already works correctly, will continue to work
- Explicit "pending" status: Already works correctly, will continue to work
- Whitespace-only status: Will be normalized to empty string and filtered correctly

## Risks

- **Low risk**: The change is a one-character fix to a comparison operator
- **Regression risk**: Mitigated by adding explicit test coverage for the empty status case
- **Breaking change risk**: None - the fix enforces the documented behavior and existing default
- **Performance risk**: None - no algorithmic changes

## Validation Plan

1. Add regression test `test_search_pets_with_empty_status_excludes_pending_pets()` 
2. Run focused catalog tests: `python3 -m pytest -q app/tests/test_pet_catalog.py`
3. Run full test suite: `python3 -m pytest -q`
4. Manual verification that `search_pets(status="")` returns only available pets
