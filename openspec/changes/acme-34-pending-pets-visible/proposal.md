# Change: Fix unavailable pets appearing in available catalog

## Why

Support reports that customers are able to see and start adoption flows for pets that should not be available yet. The catalog should not show pending pets in the default available-pets experience, as this confuses customers and creates extra work for operations.

## Source

- Jira issue: https://rajiv-shah.atlassian.net/browse/ACME-34
- Issue key: ACME-34
- Automation: Jira issue to draft PR (EKS demo)
- Evidence: `PENDING_PET_VISIBLE` log signal in `docs/logs/pending-pet-visible.ndjson`

## Assumptions

- Nova maps to `pet-103` and has `status="pending"` in the Petstore seed data.
- The request is limited to default catalog availability behavior.
- Explicit pending-pet searches should continue to work when callers request `status="pending"`.
- The bug occurs when the status parameter is an empty string, bypassing the status filter.

## Non-Goals

- Deployment changes, auth, persistence, and unrelated UI changes are out of scope.

## What Changes

- Default available-pets search excludes pending pets, even when status is an empty string.
- Explicit pending-pet searches still return pending pets when `status="pending"` is requested.
- Focused regression tests cover the pending-pet visibility bug.

## Evidence Waypoints

- `Stop 1 - Ticket`: Jira issue ACME-34 says customers are seeing pets that are not available.
- `Stop 2 - Wiki/Docs`: `docs/wiki/petstore-catalog-availability.md` states default searches must show only available pets.
- `Stop 3 - Logs`: `docs/logs/pending-pet-visible.ndjson` shows error code `PENDING_PET_VISIBLE` with `pending_pet_ids: ["pet-103"]`.
- `Stop 4 - Repo/Files`: `app/petstore_app/catalog.py` has a bug where empty status string bypasses the status filter.
- `Stop 5 - Tests/PR`: Regression tests and draft PR for human review.

## Impact

- App behavior: Adopters see only adoptable pets by default, even if status is passed as empty string.
- Tests: Catalog tests cover default available behavior, explicit pending searches, and empty status string edge case.
- Humans: Reviewers approve the product scope and merge decision.

## Human Gates

- Scope approval: Jira issue and PR review.
- Review approval: GitHub PR review.
- Merge approval: Repository maintainers.
- Deployment approval: Outside this automation.
