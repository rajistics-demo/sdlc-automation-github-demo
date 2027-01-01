# Design

## Context

The Petstore catalog search function (`app/petstore_app/catalog.py::search_pets`) accepts a status parameter with a default value of "available". The function normalizes the status by stripping whitespace and converting to lowercase. However, the current implementation has a bug: when the normalized status is an empty string (after stripping), the condition `if normalized_status and normalized_status != pet.status` evaluates the first part as falsy, causing the entire status filter to be skipped.

This means any caller that passes `status=""` or `status="  "` will receive ALL pets regardless of status, including pending pets like Nova (pet-103) that should not be visible in default searches.

The UI JavaScript (`app/web/app.js`) correctly hard-codes `pet.status === "available"` in its filter, so the bug only manifests when the backend API is called directly with empty or whitespace status values.

## Decision

- Change the status filter logic to treat empty/whitespace status as the default "available" value
- Replace the truthy check `if normalized_status and` with an explicit non-empty check
- Ensure the filter always applies when a valid status is present (including the default)
- Add regression tests that verify empty string and whitespace-only status parameters return only available pets

## Risks

- **Backward compatibility**: Callers currently relying on empty status to bypass filtering will break. Mitigation: This is the correct behavior per product rules; bypassing status filter was the bug.
- **Test coverage gap**: The existing tests don't cover empty/whitespace status. Mitigation: Adding explicit regression tests.

## Validation Plan

1. Add regression tests for empty and whitespace status parameters
2. Run full catalog test suite: `python3 -m pytest -q app/tests/test_pet_catalog.py`
3. Run all tests: `python3 -m pytest -q app/tests/`
4. Verify existing tests for explicit pending searches still pass
