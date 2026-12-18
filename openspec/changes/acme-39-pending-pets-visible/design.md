# Design

## Context

The Petstore catalog module (`app/petstore_app/catalog.py`) provides a `search_pets()` function with a `status` parameter that defaults to `"available"`. The function normalizes the status value and filters pets accordingly.

**Current bug**: When `status=""` (empty string) is passed, the normalization produces an empty string, which is falsy in Python. The filter condition `if normalized_status and normalized_status != pet.status` treats the empty string as "skip this filter", causing all pets (including pending ones) to be returned.

**Product rule violation**: Default pet search must return only available pets. Pending pets should appear only when explicitly requested with `status="pending"`.

## Decision

- Normalize empty or whitespace-only status values to `"available"` before filtering
- Keep the normalization step for trim/lowercase consistency
- Use `or "available"` pattern to provide the safe default after stripping
- Preserve all existing explicit status filtering behavior

## Risks

- **Minimal change risk**: The fix is a one-line addition that makes the default explicit
- **Backward compatibility**: Existing callers with explicit status values are unaffected
- **Test coverage**: Need regression tests to verify empty status behavior

## Validation Plan

```bash
# Run focused catalog tests
python3 -m pytest -q app/tests/test_pet_catalog.py

# Run full test suite
python3 -m pytest -q app/tests/
```
