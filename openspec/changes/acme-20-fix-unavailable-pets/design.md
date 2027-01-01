# Design

## Context

The `search_pets()` function in `app/petstore_app/catalog.py` has a status parameter with default value "available". The function uses truthiness checking on the normalized status string, which causes the filter to be bypassed when an empty string is passed.

Current code:
```python
normalized_status = status.strip().lower()
if normalized_status and normalized_status != pet.status:
    continue
```

The condition `if normalized_status` evaluates to `False` when status="" (empty string is falsy in Python), causing the status filter to be skipped entirely and allowing pending pets to appear in default search results.

## Decision

- Change status filter to always apply with explicit fallback to "available" default
- Use `filter_status = normalized_status if normalized_status else "available"` before comparison
- Add regression test to verify empty status returns only available pets
- Keep existing API contract intact (no breaking changes)

## Risks

- **Backward compatibility:** Mitigated by keeping the same API signature and default behavior
- **Performance:** No performance impact (simple conditional logic)
- **Existing callers:** UI and existing tests already expect "available" as default; fix aligns backend with UI behavior

## Validation Plan

- Run existing catalog tests: `python3 -m pytest -q app/tests/test_pet_catalog.py`
- Run all backend tests: `python3 -m pytest -q`
- Verify new regression test passes (empty status returns only available pets)
- UI smoke test to ensure UI behavior unchanged (if runtime supports)
