# Design

## Context

The petstore catalog search function (`app/petstore_app/catalog.py::search_pets()`) accepts a `status` parameter with a default value of `"available"`. The function normalizes this parameter and uses it to filter pets.

The current implementation has a bug: when checking the status filter, it uses `if normalized_status and normalized_status != pet.status`. When an empty string is passed, Python treats it as falsy, so the entire status check is skipped. This means empty-status searches return ALL pets, including pending ones.

Product rule from `docs/repo-memory/petstore-intelligence.md`:
- "Default pet search returns only available pets"
- "Pending pets can be shown only when explicitly requested and cannot be adopted"

## Decision

- Change the status filter logic from `if normalized_status and normalized_status != pet.status` to `if normalized_status != pet.status`
- This ensures the status filter always applies, even when the normalized status is an empty string
- Empty strings will never match any pet status value, so they'll be filtered out
- The default parameter value remains `status="available"` as the primary safeguard
- Keep all other filtering logic unchanged

## Risks

- **Low risk of breaking existing explicit status searches**: The change only affects behavior when empty strings are passed, which currently produces incorrect results
- **No UI impact**: The UI already hardcodes `pet.status === "available"` filtering, so this brings the backend in line with the UI
- **Mitigation**: Add regression tests for empty-status searches to prevent future regressions

## Validation Plan

- Add test: `test_search_pets_excludes_pending_by_default()` - verify default behavior
- Add test: `test_search_pets_excludes_pending_with_empty_status()` - verify empty string behavior
- Run existing tests to ensure no regressions: `python3 -m pytest -q app/tests/test_pet_catalog.py`
- Run full test suite: `python3 -m pytest -q`
