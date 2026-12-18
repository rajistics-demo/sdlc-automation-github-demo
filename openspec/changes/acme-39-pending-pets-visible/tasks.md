# Tasks

## OpenSpec Artifacts

- [x] Create proposal with source issue, assumptions, and human gates
- [x] Create spec delta with acceptance criteria
- [x] Create design with context and validation plan
- [x] Validate OpenSpec-style artifacts

## Implementation

- [x] Fix `search_pets()` to treat empty status as "available"
- [x] Add regression test for empty status parameter
- [x] Add regression test for whitespace-only status parameter
- [x] Verify existing explicit status tests still pass

## Validation

- [x] Run focused catalog tests (`pytest app/tests/test_pet_catalog.py`) - 7 passed
- [x] Run full test suite (`pytest app/tests/`) - 11 passed
- [x] Update task status with results

## Pull Request

- [ ] Create draft PR with evidence waypoints
- [ ] Include OpenSpec change path and validation results
- [ ] Add `openhands-eks-demo` label
- [ ] Add `openhands-eks-review` label as final handoff

## Jira Update

- [ ] Post PR link and validation summary to ACME-39
- [ ] Include OpenHands conversation link
- [ ] Mark AI-generated attribution

## Evidence Waypoints

- **Stop 1 - Ticket**: ACME-39 - "Customers are seeing pets that are not available"
- **Stop 2 - Wiki/Docs**: `docs/repo-memory/petstore-intelligence.md` - Product rule: "Default pet search returns only available pets"
- **Stop 3 - Logs**: Not applicable for this bug (catalog logic issue, not runtime log evidence)
- **Stop 4 - Repo/Files**: `app/petstore_app/catalog.py` lines 41, 50 - Empty status bypasses filter
- **Stop 5 - Tests/PR**: Pending implementation and validation
