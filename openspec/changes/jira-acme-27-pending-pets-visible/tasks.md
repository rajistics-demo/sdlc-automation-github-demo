# Tasks

- [x] Create OpenSpec-style change artifacts (proposal, spec delta, design, tasks)
- [x] Validate change folder structure
- [x] Add regression test for empty status string bypass
- [x] Fix status filter logic in catalog.py
- [x] Run focused catalog tests (manual verification - all passed)
- [x] Run all backend tests to verify no regressions (manual verification - all passed)
- [ ] Open draft PR with evidence and validation results
- [ ] Add openhands-eks-demo label
- [ ] Add openhands-eks-review label for code review handoff
- [ ] Post PR link and summary to Jira issue ACME-27

## Evidence Waypoints

- **Stop 1 - Ticket**: Jira ACME-27 - "Customers are seeing pets that are not available" - sparse bug report with business impact
- **Stop 2 - Wiki/Docs**: `docs/wiki/petstore-catalog-availability.md` - confirmed Nova (pet-103) is pending and must not appear in default catalog
- **Stop 3 - Logs**: `docs/logs/pending-pet-visible.ndjson` - ERROR log with PENDING_PET_VISIBLE code and pet-103 reference
- **Stop 4 - Repo/Files**: `app/petstore_app/catalog.py` line 50 - status filter could be bypassed with empty string; fixed by normalizing empty/whitespace status to "available"
- **Stop 5 - Tests/PR**: Added regression test, fixed filter logic to default empty strings to "available", manual verification passed (5 test scenarios)
