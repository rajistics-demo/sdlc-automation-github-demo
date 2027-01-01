# Change: Fix Pending Pets Visible in Available Catalog

## Why

Customers are seeing and starting adoption flows for pets that are not yet available. This creates confusion and extra work for operations staff, as pending pets should only be visible to support and operations when explicitly requesting pending status.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-26
- Trigger: jira:issue_created
- Automation: Jira issue to draft pull request

## Assumptions

- The bug is a catalog filter logic error, not a data corruption issue
- The fix should maintain backward compatibility for explicit status queries
- Pending pets must remain queryable by support and operations workflows
- The default catalog behavior must enforce available-only filtering

## Non-Goals

- Changes to pet data persistence or database schema
- Authentication or authorization changes
- UI redesign beyond fixing the availability filter
- Changes to adoption validation logic (separate from catalog search)
- Deployment or infrastructure changes

## What Changes

- Fix catalog search to properly filter out pending pets when status is not explicitly provided
- Add regression tests to verify pending pets never appear in default or available-only searches
- Maintain support for explicit pending pet queries used by operations

## Impact

- App behavior: Default catalog search will correctly show only available pets
- Tests: Added regression tests for the bug scenario (empty/default status filtering)
- Humans: Requires PR review and merge approval before deployment

## Human Gates

- Scope approval: Pending - awaiting confirmation this is the minimal safe fix
- Review approval: Pending - awaiting code review via openhands-eks-review label
- Merge approval: Pending - requires human approval before merge to main
- Deployment approval: Pending - requires human approval before production deployment
