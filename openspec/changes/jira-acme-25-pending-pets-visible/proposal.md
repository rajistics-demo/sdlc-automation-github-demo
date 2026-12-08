# Change: Fix pending pets visible in catalog search

## Why

Support reports indicate customers can see pets with pending status when searching the catalog with an empty status filter. This violates the product rule that default searches must show only available pets, creates confusion for customers attempting adoptions, and generates extra operational overhead.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-25
- Trigger: Jira webhook (issue created)
- Automation: EKS Demo - Jira issue to PR

## Assumptions

- The bug is in the backend `search_pets` function where an empty status string bypasses the status filter
- The fix requires enforcing the default status="available" behavior even when an empty string is passed
- UI code is not affected as it already filters correctly
- No deployment, auth, or schema changes are needed
- Existing tests demonstrate the correct behavior and will pass after the fix

## Non-Goals

- Changing the UI implementation (already correct)
- Modifying adoption validation logic (already correct)
- Adding new pet statuses
- Changing the API contract for explicit status filtering
- Adding authentication or authorization

## What Changes

- The `search_pets` function in `app/petstore_app/catalog.py` will treat empty status strings the same as the default "available" status
- Nova (pet-103) will be excluded from catalog results when status is empty or omitted, consistent with the product rule

## Impact

- App behavior: Empty status parameter no longer bypasses the availability filter
- Tests: Add regression test to verify empty status still filters to available pets only
- Humans: PR requires review approval before merge; deployment follows standard process

## Human Gates

- Scope approval: Automated based on bug pattern recognition
- Review approval: Required via openhands-eks-review label
- Merge approval: Required - human decision
- Deployment approval: Required - follows standard deployment process
