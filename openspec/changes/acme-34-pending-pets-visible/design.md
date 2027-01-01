# Design

## Context

The Petstore catalog stores pet availability in the `status` field. Default search behavior should return available pets only, while explicit status searches can inspect pending pets for support or operational workflows.

Currently, when `search_pets()` is called with `status=""` (empty string), the status filter is bypassed entirely because the code checks `if normalized_status and normalized_status != pet.status`, and an empty string is falsy in Python.

## Decision

- Treat empty string status the same as the default `"available"` status.
- Ensure the status filter is always applied unless the caller explicitly passes `None` (but we won't support that use case).
- Change the condition from `if normalized_status and ...` to always check status when it's the default or explicitly provided.
- Add regression coverage for Nova (`pet-103`) staying out of default available results, including when status is an empty string.
- Preserve explicit `status="pending"` searches.

## Implementation Approach

The minimal fix is to change line 50 in `app/petstore_app/catalog.py`:

**Before:**
```python
if normalized_status and normalized_status != pet.status:
    continue
```

**After:**
```python
if normalized_status != pet.status:
    continue
```

This ensures the status filter is always applied. Since `status` has a default value of `"available"`, it will never be empty unless explicitly passed as `""`, which should be treated the same as `"available"`.

## Risks

- None identified. This is a pure bug fix that makes the empty string case behave like the default case.
- A broad fix could hide pending pets from support workflows that explicitly request them, but this change preserves `status="pending"` searches.

## Validation Plan

- Add a regression test for `search_pets(status="")` to ensure pending pets are excluded.
- Run focused catalog tests for default pending-pet exclusion and explicit pending searches.
- Run the full pytest suite before opening the PR.
