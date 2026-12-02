# Change: Prevent Pending Pets from Appearing in Available Catalog

## Why

Support reports that some customers are seeing pets marked as "pending" in the available pets catalog and can begin adoption flows for pets that should not yet be publicly available. This creates customer confusion and extra operational work. Only pets with `status="available"` should appear in the default customer-facing catalog experience.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-19
- Trigger: Jira webhook `jira:issue_created`
- Automation: EKS Demo - Jira Issue to PR

## Assumptions

- The backend `search_pets` function correctly defaults to `status="available"` and this behavior should be preserved
- The UI should match the backend's filtering behavior
- Pending pets are intentionally excluded from the default customer experience
- The fix can be implemented without schema changes, new dependencies, or deployment configuration changes
- The existing test infrastructure is sufficient for regression coverage

## Non-Goals

- Changing the backend API or adding new status values
- Implementing a separate "pending pets" view for customers
- Modifying the adoption order validation logic (already correctly validates status)
- Adding authentication or authorization logic
- Changing data persistence or storage mechanisms

## What Changes

- Add comprehensive regression tests to verify pending pets are excluded from default searches
- Verify and document that UI filtering logic correctly excludes pending pets
- Update test coverage to explicitly test the Nova (pet-103) pending pet scenario from the log evidence

## Impact

- App behavior: No change to correct behavior; prevents regression that would show pending pets
- Tests: New regression tests added to `test_pet_catalog.py` to prevent future regressions
- Humans: Requires PR review approval and merge approval before deployment

## Human Gates

- Scope approval: Implementation ready (regression test and verification)
- Review approval: Required via `openhands-eks-review` label
- Merge approval: Required by repository maintainers  
- Deployment approval: Required by operations team
