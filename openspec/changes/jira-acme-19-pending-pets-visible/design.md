# Design

## Context

The Petstore application has two layers of catalog filtering:

1. **Backend** (`app/petstore_app/catalog.py`): The `search_pets` function accepts a `status` parameter that defaults to `"available"`. This correctly implements the product rule that default searches return only available pets.

2. **UI** (`app/web/app.js`): The JavaScript rendering logic filters the local pets array before display. The filter includes a check for `pet.status === "available"`.

3. **Adoption validation** (`app/petstore_app/adoptions.py`): The `create_adoption_order` function validates that `pet.status != "available"` and raises a ValueError if attempted on pending pets.

The log evidence (`docs/logs/pending-pet-visible.ndjson`) indicates a `PENDING_PET_VISIBLE` error occurred, suggesting that at some point pending pets were visible in the customer-facing UI. The specific pet is Nova (pet-103), which has `status="pending"`.

## Decision

- **Add regression tests** that explicitly verify pending pets do not appear in default searches
- **Verify backend behavior** with focused tests for the default status parameter
- **Verify UI filtering** by reviewing the current app.js logic against the product requirements
- **Document the fix** in the OpenSpec artifacts and PR description with evidence waypoints

The existing code appears to have the correct filtering logic in place. This change focuses on adding comprehensive regression tests to prevent future issues and documenting the investigation.

## Risks

- **Risk**: Tests pass but a different code path exposes pending pets
  - **Mitigation**: Review all entry points; verify both backend and UI filtering

- **Risk**: The issue was already fixed and no code change is needed
  - **Mitigation**: Document the investigation, add regression tests, and verify current behavior is correct

- **Risk**: Missing test infrastructure (pytest not available in environment)
  - **Mitigation**: Add tests that will run in CI; document that sandbox validation was limited

## Validation Plan

1. Add regression tests to `app/tests/test_pet_catalog.py`:
   - Test that default search excludes pending pets
   - Test that species search excludes pending pets  
   - Test that Nova (pet-103) specifically does not appear in default results

2. Verify existing adoption validation tests cover pending pet rejection

3. Document code review of UI filtering logic in app.js

4. Run validation commands:
   ```bash
   python3 -m pytest -q app/tests/test_pet_catalog.py
   python3 -m pytest -q app/tests/test_adoptions.py
   python3 -m pytest -q
   ```

## Evidence Waypoints

**Stop 1 - Ticket**: Jira ACME-19 reports customers seeing pending pets in available catalog

**Stop 2 - Wiki/Docs**: Reviewed `docs/wiki/petstore-catalog-availability.md` which confirms Nova (pet-103) is the pending pet and `PENDING_PET_VISIBLE` indicates a catalog regression

**Stop 3 - Logs**: Reviewed `docs/logs/pending-pet-visible.ndjson` showing error_code `PENDING_PET_VISIBLE` for pet-103 in the available-pets experience

**Stop 4 - Repo/Files**: 
- `app/petstore_app/catalog.py` - search_pets defaults to status="available" ✓
- `app/web/app.js` - UI filters for pet.status === "available" ✓
- `app/petstore_app/adoptions.py` - create_adoption_order validates status ✓

**Stop 5 - Tests/PR**: Adding regression tests and opening draft PR
