# Change: Prevent Pending Pets from Appearing in Available Catalog

## Why

Support reports that some customers are able to see and start adoption flows for pets that should not be available yet. This is confusing customers and creating extra work for operations. According to the PENDING_PET_VISIBLE error log, Nova (pet-103) with status="pending" is appearing in the available-pets experience when only available pets should be shown.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-40
- Jira issue key: ACME-40
- Trigger: Jira webhook (issue created)
- Automation: EKS SDLC Automation Demo

## Assumptions

- The backend `search_pets()` function correctly defaults to `status="available"` and is not the source of the bug
- The backend `create_adoption_order()` function already validates that pets must be available before adoption
- The issue is in the UI layer where the catalog display logic may not be filtering pending pets
- Nova (pet-103) is the known test case with status="pending"
- No deployment, schema, or infrastructure changes are needed
- No new dependencies are required

## Non-Goals

- Changing the backend Python API (already correct)
- Modifying adoption order validation (already protected)
- Adding new pet statuses beyond available/pending
- Changing the data model or persistence layer
- UI redesign or new features

## What Changes

- Ensure the UI JavaScript properly filters pets by status="available" in all rendering scenarios
- Add regression tests to verify pending pets are excluded from the default catalog
- Add backend tests to verify default status filtering behavior

## Impact

- App behavior: Pending pets will be reliably excluded from the available-pets catalog in the UI
- Tests: New backend and UI tests ensure pending pets remain hidden
- Humans: Customers will no longer see or attempt to adopt unavailable pets, reducing confusion and support load

## Human Gates

- Scope approval: Required before implementation (automated for demo)
- Review approval: Required before merge
- Merge approval: Required by repository maintainers
- Deployment approval: Required before production release
