# Change: Fix Pending Pets Visible in Available Catalog

## Why

Support reports that customers are seeing pets marked as "pending" in the available pet catalog and can start adoption flows for them. This violates the product rule that only available pets should appear in default search results, creating confusion for customers and extra work for operations.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-43
- Trigger: Jira webhook event (issue created with label "claude-mock-run")
- Automation: EKS Jira-to-PR factory

## Assumptions

- The `status` parameter default of `"available"` is the intended product behavior
- Empty status strings should be normalized to "available" rather than bypassing the filter
- Existing callers passing explicit `status="pending"` or `status="available"` are unaffected
- The fix requires only logic changes, no schema or deployment changes

## Non-Goals

- Changes to pet data model or status values
- New status types or transitions
- UI redesign
- Changes to adoption flow validation
- Persistence or database changes

## What Changes

- Fix the status filter in `app/petstore_app/catalog.py` (line 50) to correctly handle empty status strings
- Add regression tests to verify default and empty-status searches return only available pets

## Impact

- App behavior: Empty status strings will now correctly filter to available pets only (matching the documented default)
- Tests: Added test cases for default status behavior and empty status string handling
- Humans: Code review and QA approval required before merge

## Human Gates

- Scope approval: Automated (bounded bug fix)
- Review approval: Required (openhands-eks-review label)
- Merge approval: Required (human reviewer)
- Deployment approval: Required (after merge)
