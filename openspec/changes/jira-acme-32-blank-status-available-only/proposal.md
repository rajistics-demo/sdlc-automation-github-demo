# Change: Treat Empty Status Filter as Available-Only Search

## Why

The pet catalog's search function should treat an empty or whitespace-only status filter the same as the default "available" status. This ensures that callers who pass blank status values see only adoptable pets, maintaining the product rule that pending pets appear only when explicitly requested.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-32
- Trigger: Jira issue created webhook
- Automation: EKS 0.136.0 SDLC Demo

## Assumptions

- The default parameter `status="available"` already works correctly
- Explicit `status="pending"` searches for staff should continue to work
- Pending pets (like Nova, pet-103) should never appear in available-only results
- The fix should handle both empty strings and whitespace-only strings

## Non-Goals

- Changing the catalog data model or storage
- Altering pending pet adoption validation rules
- UI changes to status filter controls
- Performance optimization
- New dependencies or deployment changes

## What Changes

- Normalize empty or whitespace-only status parameters to "available" before filtering
- Add regression tests verifying blank status excludes pending pets
- Preserve existing explicit status="pending" searches

## Impact

- App behavior: Empty/whitespace status filters now return only available pets
- Tests: New regression tests added to prevent this bug from recurring
- Humans: Requires scope, review, and merge approval; no deployment automation

## Human Gates

- Scope approval: Pending - awaiting confirmation this is the smallest safe fix
- Review approval: Pending - requires code review via openhands-review label
- Merge approval: Pending - human merges after review
- Deployment approval: Pending - deployment is manual
