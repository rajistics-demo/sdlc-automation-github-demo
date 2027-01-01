# Change: Fix Pending Pets Appearing in Default Search

## Why

Support reports that customers are seeing pets that are not available yet. Customers can start adoption flows for pending pets, which confuses them and creates extra work for operations. According to the product rule: "Default pet search returns only available pets. Pending pets can be shown only when explicitly requested and cannot be adopted."

The backend `search_pets()` function in `app/petstore_app/catalog.py` has a bug in its status filter logic. When an empty status string is passed, the filter is bypassed entirely, allowing pending pets to appear in results.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-20
- Trigger: Jira issue created webhook
- Automation: EKS Demo - Jira Issue to PR

## Assumptions

- The default status should remain "available" (not changing the API contract)
- Empty status parameter is considered a bug, not a feature
- The UI already filters correctly; this is a backend-only fix
- No schema or data model changes required

## Non-Goals

- Not changing the ability to explicitly search for pending pets when status="pending"
- Not modifying the UI (it already filters correctly)
- Not changing the Pet data model or database schema
- Not adding new API endpoints

## What Changes

- Fix the status filtering logic in `search_pets()` to ensure the default status filter ("available") is always applied unless explicitly overridden
- Add regression test to verify empty status parameter returns only available pets

## Impact

- App behavior: Backend search will correctly filter out pending pets by default
- Tests: New regression test added, all existing tests continue to pass
- Humans: Requires PR review, merge approval, and deployment decision

## Human Gates

- Scope approval: Automated based on bug report
- Review approval: Required - awaiting code review
- Merge approval: Required - human decision
- Deployment approval: Required - human decision
