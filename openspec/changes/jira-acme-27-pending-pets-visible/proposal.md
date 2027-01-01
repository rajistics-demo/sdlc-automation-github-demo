# Change: Fix pending pets appearing in available catalog

## Why

Support reports that some customers are able to see and start adoption flows for pets that should not be available yet. This is confusing customers and creating extra work for operations. The catalog search must enforce that only pets with `status="available"` appear in the default customer-facing experience.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-27
- Trigger: Jira webhook `jira:issue_created`
- Automation: SDLC Automation Demo (EKS)

## Assumptions

- The backend search function is the authoritative filter for catalog availability
- The status filter logic needs to be more explicit to prevent bypassing with empty strings
- Existing tests for explicit status searches should continue to work
- No database or persistence layer changes are needed
- The fix is safe to deploy without feature flags

## Non-Goals

- Authentication or authorization changes
- Deployment configuration changes
- UI redesign or new filtering features
- Changes to adoption order validation (already correct)
- Database schema changes

## What Changes

- Backend catalog search will strictly enforce status filtering, preventing empty string bypass
- New regression test will verify that attempts to bypass status filtering still return only available pets
- Backend tests will confirm pending pets never appear in default or available-only searches

## Impact

- App behavior: Pending pets will never appear in customer-facing catalog searches regardless of how the search is called
- Tests: Added regression test to prevent future bypass vulnerabilities
- Humans: Operations team will no longer need to handle confused customers who see unavailable pets

## Human Gates

- Scope approval: Pending (human review of change artifacts)
- Review approval: Pending (openhands-review label)
- Merge approval: Pending (human reviewer)
- Deployment approval: Pending (after merge)
