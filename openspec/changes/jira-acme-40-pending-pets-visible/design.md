# Design

## Context

The Petstore demo has a simple three-tier architecture:
- **Backend** (`app/petstore_app/catalog.py`): Python module with `search_pets()` that defaults to `status="available"`
- **Backend** (`app/petstore_app/adoptions.py`): Python module with `create_adoption_order()` that validates pet availability
- **UI** (`app/web/app.js`): Static JavaScript that renders pets from an in-memory array

The backend is already correct - `search_pets()` defaults to `status="available"` and `create_adoption_order()` validates status. The issue is in the UI layer.

Investigation findings:
- `app/web/app.js` line 17 currently includes `&& pet.status === "available"` in the filter
- The Playwright test at `app/web/tests/catalog-search.playwright.mjs` expects pending pets to be excluded
- The log file `docs/logs/pending-pet-visible.ndjson` documents that Nova (pet-103) was seen in the available-pets view
- The wiki at `docs/wiki/petstore-catalog-availability.md` confirms the product rule

## Decision

- **Add backend regression tests** to verify `search_pets()` correctly excludes pending pets by default and when searching by species
- **Add UI regression tests** using Playwright to verify pending pets don't appear in the catalog and show empty state when searched directly
- **Verify the UI filter logic** ensures `pet.status === "available"` is properly applied

The UI JavaScript already has the correct filter on line 17. The focus will be on adding comprehensive test coverage to prevent regression, as the existing Playwright test already validates this behavior.

## Risks

- **Low**: The backend is already protected with status validation
- **Low**: The UI filter logic appears correct; adding tests to verify it works as expected
- **Low**: No production data or deployment changes required

## Validation Plan

- Run backend tests: `python3 -m pytest -xvs app/tests/test_pet_catalog.py`
- Run all backend tests: `python3 -m pytest -q app/tests/`
- Run UI Playwright test (when environment supports it):
  ```bash
  python3 skills/sdlc-qa/scripts/with_server.py \
    --server "python3 -m http.server 4173 --directory app/web" \
    --port 4173 \
    -- node app/web/tests/catalog-search.playwright.mjs \
       --url http://localhost:4173
  ```
