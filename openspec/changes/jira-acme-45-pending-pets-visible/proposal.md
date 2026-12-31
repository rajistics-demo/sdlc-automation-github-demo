# Change: Fix Pending Pets Visible in Available Catalog

## Why

Customers are seeing pets with "pending" status in the default available-pets catalog, causing confusion and creating extra operational work. The default catalog search must return only pets with "available" status to match business requirements and customer expectations.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-45
- Trigger: Jira issue_created webhook
- Automation: EKS Demo SDLC Automation

## Assumptions

- The bug is in the catalog search filter logic, not in the data model or UI
- Pending pets should still be searchable when explicitly requested with `status="pending"`
- No persistence layer changes are needed
- The fix is a simple filter condition correction

## Non-Goals

- Changing the pet status model or adding new statuses
- Modifying the UI beyond ensuring it respects the backend filter
- Adding new catalog features or filters
- Deployment or infrastructure changes
- Database or persistence changes

## What Changes

- Fix the status filter in `search_pets()` to properly enforce the default `status="available"` parameter
- Add regression tests to ensure default searches exclude pending pets
- Add regression tests to ensure explicit pending searches still work

## Impact

- App behavior: Default searches will correctly return only available pets; pending pets will only appear in explicit pending-status searches
- Tests: New regression tests added to prevent this bug from recurring
- Humans: Requires code review approval before merge; deployment approval before production release

## Human Gates

- Scope approval: Pending - awaiting confirmation this fix addresses the root cause
- Review approval: Pending - PR needs human code review
- Merge approval: Pending - requires human approval after review
- Deployment approval: Pending - requires human approval before production deployment
