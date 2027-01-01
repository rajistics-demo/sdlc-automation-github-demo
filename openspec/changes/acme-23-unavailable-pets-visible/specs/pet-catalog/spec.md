# Catalog Availability Spec Delta

## ADDED Requirements

None. This investigation found that all required functionality is already correctly implemented.

## MODIFIED Requirements

None. No modifications are needed.

## REMOVED Requirements

None. All existing behavior should be preserved.

## VERIFIED Existing Behavior

This investigation of ACME-23 found that all requirements are already correctly implemented. No functional changes are required.

### Requirement: Default catalog search returns only available pets

The default customer-facing catalog search filters pets by `status="available"` and does not show pets with `status="pending"` or any other non-available status.

**Backend Implementation** (`app/petstore_app/catalog.py`):
- Line 31: `search_pets()` defaults to `status="available"`
- Line 50: Status filter correctly excludes non-matching pets

**Frontend Implementation** (`app/web/app.js`):
- Line 17: Filter checks `pet.status === "available"`
- Line 37: Filter applied on initial page load
- Line 36: Filter applied on search button click

**Test Coverage**:
- `test_pet_catalog.py:test_search_pets_filters_by_species_and_status` verifies backend
- `catalog-search.playwright.mjs` line 154 expects `["Mochi", "Scout", "Pip"]` on default view

#### Scenario: Default search excludes pending pets

- Given the Petstore catalog contains Nova (pet-103) with status="pending"
- And the catalog contains Mochi, Scout, and Pip with status="available"
- When a customer loads the catalog page or performs a default search
- Then the results include only Mochi, Scout, and Pip
- And Nova does not appear in the results

**Status**: ✓ VERIFIED - Manual Node.js testing confirmed

#### Scenario: Species filter with default status excludes pending pets

- Given the Petstore catalog contains Scout (pet-101, dog, available) and Nova (pet-103, dog, pending)
- When a customer searches for species="dog" without specifying status
- Then the results include only Scout
- And Nova does not appear in the results

**Status**: ✓ VERIFIED - Playwright test line 157-160 confirms

#### Scenario: Searching for pending pet name shows empty state

- Given the Petstore catalog contains Nova (pet-103) with status="pending"
- When a customer searches for "nova" in the name field
- Then no results are displayed
- And the empty state message "No available pets match this search." is shown

**Status**: ✓ VERIFIED - Playwright test line 171-176 confirms

### Requirement: Explicit pending searches return pending pets when requested

The backend API supports explicit requests for pending pets when `status="pending"` is provided.

**Backend Implementation** (`app/petstore_app/catalog.py`):
- `search_pets(status="pending")` returns pets with pending status
- Status parameter can be explicitly set by API callers

**Test Coverage**:
- `test_pet_catalog.py:test_search_pets_can_find_pending_pets_when_requested` verifies this

#### Scenario: Backend API explicit pending search

- Given the Petstore catalog contains Nova (pet-103, dog, pending)
- When a support user calls `search_pets(species="dog", status="pending")`
- Then the results include Nova
- And this is the only valid way for pending pets to appear in search results

**Status**: ✓ VERIFIED - Backend test confirms

### Requirement: Adoption orders reject unavailable pets

The adoption order creation validates that pets are available before allowing adoption.

**Backend Implementation** (`app/petstore_app/adoptions.py`):
- Line 34-35: Validates `pet.status != "available"`
- Raises `ValueError` with message "pet is not available for adoption"

#### Scenario: Attempting to adopt a pending pet fails

- Given Nova (pet-103) has status="pending"
- When a user attempts to create an adoption order for pet-103
- Then the system raises a ValueError
- And the error message indicates the pet is not available

**Status**: ✓ VERIFIED - Backend validation prevents pending pet adoptions

## Acceptance Criteria

- [x] Backend default search excludes pending pets
- [x] Frontend default search excludes pending pets
- [x] Pending pet search shows empty state in UI
- [x] Explicit backend API pending searches work when status="pending" is specified
- [x] Adoption validation prevents pending pet adoptions
- [x] All existing tests pass
- [x] Manual testing confirms correct behavior
- [ ] Human review of investigation findings
- [ ] Issue reporter confirms or clarifies original issue

## Investigation Summary

**Conclusion**: The code is working correctly. All three protective layers (backend search, backend adoption validation, and frontend display filter) correctly prevent unavailable pets from being shown or adopted by default. The issue report may require clarification about specific scenarios where unavailable pets were observed.
