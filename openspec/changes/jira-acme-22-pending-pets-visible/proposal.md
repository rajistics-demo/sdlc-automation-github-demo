# Change: Fix Pending Pets Visible in Catalog

## Why

Support reports that some customers are able to see and start adoption flows for pets that should not be available yet. This is confusing customers and creating extra work for operations. The catalog search should only show available pets by default, never pending pets unless explicitly requested.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-22
- Trigger: Jira webhook (issue_created)
- Automation: EKS Demo SDLC Automation

## Assumptions

- The backend `search_pets` function has a filtering bug that allows pending pets to appear when an empty status string is passed
- The UI correctly filters by `status === "available"`
- The fix should validate that the status parameter is non-empty before applying the filter
- No database schema or deployment changes are needed
- Existing test coverage needs expansion to catch this edge case

## Non-Goals

- Changes to the UI implementation
- Changes to pet data schema or storage
- Changes to adoption workflow logic
- New features or filters beyond fixing the bug
- Changes to authentication or authorization

## What Changes

- Backend catalog search will properly filter out pending pets even when an empty status string is provided
- New regression tests will verify default and empty-status searches exclude pending pets
- The fix ensures that only an explicit `status="pending"` request can show pending pets

## Impact

- App behavior: Default catalog searches will correctly exclude pending pets in all cases
- Tests: Added regression tests for empty status parameter edge case
- Humans: Customers will no longer see or attempt to adopt unavailable pets

## Human Gates

- Scope approval: Humans review and confirm the change addresses the support reports
- Review approval: Code review required before merge
- Merge approval: Human approval required to merge to main
- Deployment approval: Humans decide when to deploy to production
