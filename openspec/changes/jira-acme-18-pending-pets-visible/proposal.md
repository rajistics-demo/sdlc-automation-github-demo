# Change: Fix pending pets visible in default search

## Why

Support reports that customers are seeing pets marked as "pending" in their default search results, which should only show available pets. This creates confusion and allows customers to start adoption flows for pets that aren't ready yet, generating extra work for operations teams.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-18
- Trigger: jira:issue_created webhook
- Automation: EKS Demo - Jira Issue to PR

## Assumptions

- The backend `search_pets()` function is the authoritative search API
- Default search behavior should filter to `status="available"` 
- Empty or missing status parameters should be treated as requests for available pets only
- Explicit `status="pending"` searches are intentional and should still work

## Non-Goals

- Changing the UI search implementation (already correct)
- Modifying the adoption validation logic
- Adding new pet statuses beyond available/pending
- Changing data persistence or storage

## What Changes

- Backend search will treat empty status parameter as `status="available"`
- Callers must explicitly request `status="pending"` to see pending pets
- Tests will verify that default and empty-status searches exclude pending pets

## Impact

- App behavior: Default backend searches will now correctly exclude pending pets, matching the UI behavior and product rules
- Tests: Add regression tests for empty status parameter and default search behavior  
- Humans: Operations teams will see fewer confused customer inquiries; PR requires review and merge approval

## Human Gates

- Scope approval: Pending - awaiting confirmation this matches the intended product behavior
- Review approval: Pending - requires openhands-review and human reviewer approval
- Merge approval: Pending - human must approve and merge the PR
- Deployment approval: Pending - deployment decision remains with product team
