# Tasks

## Evidence Waypoints

- [x] Stop 1 - Ticket: ACME-40 describes customers seeing pending pets in available catalog
- [x] Stop 2 - Wiki/Docs: Reviewed `docs/wiki/petstore-catalog-availability.md` confirming Nova (pet-103) must not appear in default view
- [x] Stop 3 - Logs: Found `docs/logs/pending-pet-visible.ndjson` with PENDING_PET_VISIBLE error showing pet-103 was visible
- [x] Stop 4 - Repo/Files: Investigated `app/web/app.js` (UI filter), `app/petstore_app/catalog.py` (backend search), and `app/petstore_app/adoptions.py` (adoption validation)
- [ ] Stop 5 - Tests/PR: Add regression tests and open draft PR

## Implementation Tasks

- [x] Create OpenSpec-style change artifacts (proposal, spec delta, design, tasks)
- [x] Validate OpenSpec artifacts
- [x] Add backend regression tests for default status filtering
- [x] Verify UI filter logic is correct (line 17 of app.js properly checks pet.status === "available")
- [x] Review existing UI Playwright test (already validates pending pets are excluded)
- [ ] Run backend test suite (pytest not available in sandbox - noted as setup gap)
- [ ] Document validation results
- [ ] Open draft pull request with evidence and assumptions
- [ ] Add `openhands-eks-demo` label to PR
- [ ] Add `openhands-eks-review` label to handoff to code review
- [ ] Post PR link and summary back to Jira issue ACME-40

## Human Approvals

- [ ] Scope approval (pending)
- [ ] Code review approval (pending)
- [ ] Merge approval (pending)
- [ ] Deployment approval (pending)
