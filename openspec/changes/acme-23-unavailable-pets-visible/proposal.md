# Change: Investigate unavailable pets visibility issue

## Why

Support reports that some customers are able to see and start adoption flows for pets that should not be available yet. This is confusing customers and creating extra work for operations.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-23
- Summary: "Customers are seeing pets that are not available"
- Priority: Medium
- Status: To Do
- Project: ACME (Acme Demos)

## Investigation Summary

After thorough investigation of the codebase:

1. **Backend Validation (catalog.py)**: The `search_pets` function correctly defaults to `status="available"` and filters appropriately.
2. **Backend Adoption (adoptions.py)**: The `create_adoption_order` function correctly validates that `pet.status == "available"` before allowing adoption (line 34-35).
3. **Frontend Filter (app.js)**: The UI correctly filters pets with the condition `pet.status === "available"` (line 17).
4. **Data Integrity**: The pets array has 3 available pets (Mochi, Scout, Pip) and 1 pending pet (Nova).
5. **Testing**: Both backend tests and manual filter logic testing confirm that pending pets are correctly filtered out.

## Findings

The current code is working as expected. All three layers (backend search, backend adoption validation, and frontend display) correctly filter out unavailable pets. Manual testing of the filter logic confirms that Nova (pending status) is correctly excluded from the default view.

## Assumptions

- The issue report refers to pets with `status="pending"` being visible when they shouldn't be
- The default catalog view should show only pets with `status="available"`
- Explicit requests for pending pets (via backend API with `status="pending"`) should continue to work
- The UI does not currently provide a mechanism to explicitly request pending pets

## Non-Goals

- Adding new pet statuses or status filters to the UI
- Changing the backend API contract
- Deployment changes, authentication, or persistence layer modifications
- Performance optimizations

## What Changes

Given that the investigation found the code working correctly, the changes focus on:

1. **Additional Test Coverage**: Add comprehensive UI-level tests to ensure the filtering behavior is protected against future regressions
2. **Documentation**: Document the investigation findings and the correct behavior
3. **Validation**: Ensure all existing tests pass and add edge case coverage

## Evidence Waypoints

- `Stop 1 - Ticket`: Jira ACME-23 sparse bug report about customers seeing unavailable pets
- `Stop 2 - Wiki/Docs`: Product rules in `docs/repo-memory/petstore-intelligence.md` confirm "Default pet search returns only available pets"
- `Stop 3 - Logs`: No error logs found; manual testing shows correct behavior
- `Stop 4 - Repo/Files`: 
  - `app/petstore_app/catalog.py`: Backend search with correct status filtering
  - `app/petstore_app/adoptions.py`: Adoption validation prevents pending pet adoptions
  - `app/web/app.js`: Frontend filter correctly checks `pet.status === "available"`
- `Stop 5 - Tests/PR`: Additional test coverage and documentation PR for human review

## Impact

- **Code**: No functional changes required; code is working correctly
- **Tests**: Enhanced test coverage to protect against future regressions
- **Documentation**: Clear record of investigation and expected behavior
- **Operations**: Provides evidence that the system is working as designed

## Human Gates

- **Investigation Review**: Confirm that the investigation approach was thorough
- **Test Coverage Review**: Verify that the additional tests provide adequate protection
- **Issue Resolution**: Determine if the original issue report needs clarification or if it was based on a misunderstanding
- **PR Review**: Standard code review process
- **Merge Approval**: Repository maintainers decide on merge timing
- **Deployment**: Outside this automation scope
