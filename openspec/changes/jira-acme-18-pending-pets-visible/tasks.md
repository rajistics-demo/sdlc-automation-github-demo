# Tasks

## Implementation

- [x] Create OpenSpec-style change artifacts (proposal, design, spec, tasks)
- [x] Validate OpenSpec artifacts
- [ ] Reproduce the bug with a failing test
- [ ] Fix the status filter logic in `catalog.py`
- [ ] Add regression tests for empty status parameter
- [ ] Run focused validation: `python3 -m pytest -q app/tests/test_pet_catalog.py`
- [ ] Run full test suite: `python3 -m pytest -q`
- [ ] Create draft PR with evidence waypoints
- [ ] Add `openhands-eks-demo` label to PR
- [ ] Add `openhands-eks-review` label as final handoff
- [ ] Post results to Jira issue ACME-18

## Evidence Waypoints

- **Stop 1 - Ticket**: Jira ACME-18 - "Customers are seeing pets that are not available"
- **Stop 2 - Wiki/Docs**: `docs/repo-memory/petstore-intelligence.md` - confirmed product rule: "Default pet search returns only available pets"
- **Stop 3 - Logs**: Not applicable for this bug (no log attachments in ticket)
- **Stop 4 - Repo/Files**: `app/petstore_app/catalog.py` lines 50-51 - found status filter bug with empty string check
- **Stop 5 - Tests/PR**: Adding regression tests, will update with PR link

## Validation Results

- OpenSpec validation: Pending
- Unit tests: Pending
- Full test suite: Pending
