# Petstore Demo App

Small Petstore application used by the SDLC automation scenarios.

The app is intentionally simple. It gives OpenHands enough real behavior to review, test, document, and explain.

## Domains

- pet search
- species and status filters
- adoption order validation
- donation totals
- lightweight browser workflow

## Backend Regression Tests

The Petstore backend has a test suite covering core catalog and adoption functionality.

### Running Backend Tests

From the repository root:

```bash
python3 -m pytest -q app/tests/
```

This runs all backend regression tests in `app/tests/`:
- `test_pet_catalog.py` - Pet search, filtering, and validation
- `test_adoptions.py` - Adoption order and donation logic

### Test Coverage

The backend tests verify:
- Pet search by species, status, and tags
- Pending pet visibility rules
- Search result limits and validation
- Adoption order processing
- Donation calculations
