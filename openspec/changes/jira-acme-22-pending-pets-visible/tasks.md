# Tasks

## Evidence Waypoints

- [x] **Stop 1 - Ticket**: Jira ACME-22 describes customers seeing unavailable pets in catalog
- [x] **Stop 2 - Wiki/Docs**: Reviewed `docs/repo-memory/petstore-intelligence.md` - confirms "Default pet search returns only available pets"
- [x] **Stop 3 - Logs**: No logs attached to ticket; root cause identified through code analysis
- [x] **Stop 4 - Repo/Files**: Found bug in `app/petstore_app/catalog.py` line 50 - empty status bypasses filter
- [ ] **Stop 5 - Tests/PR**: Tests added, validation run, PR created

## Implementation Tasks

- [x] Create OpenSpec change artifacts (proposal, spec, design, tasks)
- [x] Validate OpenSpec artifacts with validation script
- [ ] Fix catalog.py status filter condition (line 50)
- [ ] Add regression test for empty status parameter
- [ ] Run focused catalog tests
- [ ] Run full test suite
- [ ] Create draft PR with evidence and validation results
- [ ] Add openhands-eks-demo label to PR
- [ ] Add openhands-eks-review label as final handoff
- [ ] Post PR link and summary back to Jira ACME-22

## Validation Checklist

- [ ] Catalog tests pass: `python3 -m pytest -q app/tests/test_pet_catalog.py`
- [ ] Full test suite passes: `python3 -m pytest -q`
- [ ] Reproduction case verified: `search_pets(status="")` excludes pending pets

## Human Approval Gates

- [ ] Scope approval: Humans confirm fix addresses customer reports
- [ ] Code review: Humans review implementation and tests  
- [ ] Merge approval: Humans approve merge to main
- [ ] Deployment: Humans decide production deployment timing
