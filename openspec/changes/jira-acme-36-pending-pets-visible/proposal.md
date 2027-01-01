# Change: Fix Pending Pets Visible in Catalog

## Why

Support reports that some customers are able to see and start adoption flows for pets that should not be available yet. This is confusing customers and creating extra work for operations. The catalog search must enforce availability rules consistently, returning only available pets by default.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-36
- Trigger: Jira webhook (issue_created)
- Automation: EKS Demo SDLC Factory

## Assumptions

- The bug is in the backend catalog search logic, not the UI
- Empty or whitespace-only status parameters should be treated as the default "available" status
- Existing tests for explicit pending pet searches must continue to pass
- No database, auth, or deployment changes are needed

## Non-Goals

- Changing the UI implementation (already correctly filters by available)
- Adding new pet statuses beyond available/pending
- Modifying adoption flow logic
- Database or persistence layer changes

## What Changes

- Backend catalog search will reject empty/whitespace status values and enforce the "available" default
- Status filter logic will be more defensive against missing or malformed status parameters

## Impact

- App behavior: Default searches and searches with empty status will correctly return only available pets
- Tests: Add regression tests for empty status parameter handling
- Humans: Requires PR review and merge approval before deployment

## Human Gates

- Scope approval: Pending (automated implementation)
- Review approval: Pending (requires human reviewer via openhands-eks-review label)
- Merge approval: Pending (requires human approval)
- Deployment approval: Pending (requires human deployment decision)
