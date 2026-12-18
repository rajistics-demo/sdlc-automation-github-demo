# Change: Fix Pending Pets Visible in Catalog

## Why

Support reports that customers are seeing pets marked as "pending" in the available pet catalog and can start adoption flows for them. This creates confusion and extra operational work. The catalog search should return only available pets by default, showing pending pets only when explicitly requested.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-39
- Trigger: Jira webhook (issue_created)
- Automation: EKS Jira-to-PR Demo

## Assumptions

- The backend search function (`search_pets`) is the source of truth for filtering logic
- Empty status parameter should be treated as a request for available pets (the safe default)
- Existing explicit status filtering (e.g., `status="pending"`) should continue to work
- No persistence layer or API changes are needed

## Non-Goals

- Changes to pet data storage or database schema
- UI redesign or new filtering features
- Authentication or authorization changes
- Deployment configuration changes

## What Changes

- Backend: Fix `search_pets()` to treat empty/whitespace-only status as "available" 
- Tests: Add regression tests verifying that empty status returns only available pets
- Tests: Verify existing explicit status filtering still works

## Impact

- **App behavior**: Calling `search_pets(status="")` will now correctly return only available pets instead of all pets
- **Tests**: New test cases added to prevent regression
- **Humans**: Review required to confirm the fix addresses the reported issue; merge and deployment approval needed

## Human Gates

- Scope approval: Automated (bounded bug fix)
- Review approval: Required (via openhands-review label)
- Merge approval: Required (human reviewer)
- Deployment approval: Required (human operator)
