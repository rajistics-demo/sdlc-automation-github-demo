# Tasks: Fix Pending Pets Visible in Available Catalog

## Implementation Tasks

- [x] **Stop 1 - Ticket**: Reviewed ACME-43 - customers seeing pets that are not available
- [x] **Stop 2 - Wiki/Docs**: Reviewed `docs/repo-memory/petstore-intelligence.md` - confirmed product rule: "Default pet search returns only available pets"
- [x] **Stop 3 - Logs**: No log attachments in ticket; issue is a logic bug, not a runtime error
- [x] **Stop 4 - Repo/Files**: Found root cause in `app/petstore_app/catalog.py` line 50 - empty status string bypasses filter
- [ ] **Stop 5 - Tests/PR**: Add regression tests, implement fix, validate, open draft PR

### Detailed Tasks

- [x] Create OpenSpec change artifacts (proposal, design, tasks, spec delta)
- [x] Reproduce the bug: `search_pets(status="")` returns pending pet Nova
- [ ] Update `catalog.py` - Remove truthiness check from status filter (line 50)
- [ ] Add test case for default status behavior (no status argument)
- [ ] Add test case for empty status string behavior
- [ ] Run all catalog tests
- [ ] Run full test suite
- [ ] Create feature branch `codex/eks-demo-acme-43`
- [ ] Commit changes with descriptive message
- [ ] Push branch and open draft PR
- [ ] Add label `openhands-eks-demo` to PR
- [ ] Add label `openhands-eks-review` to PR (final handoff)
- [ ] Post PR link and summary to ACME-43

## Validation Plan

### Unit Tests
```bash
python3 -m pytest -q app/tests/test_pet_catalog.py
```

### Full Test Suite
```bash
python3 -m pytest -q
```

### Expected Results
- All existing tests pass
- New tests verify default and empty status both filter to available pets only
- Nova (pending pet) does not appear in default or empty-status searches

## Human Gates

- [ ] Code review approval
- [ ] QA validation approval  
- [ ] PR merge approval
- [ ] Deployment approval

## Evidence Checklist

- [x] Source issue link recorded
- [x] Product rules documented (petstore-intelligence.md)
- [x] Root cause identified (catalog.py line 50)
- [ ] Regression tests added
- [ ] All tests passing
- [ ] PR created with evidence waypoints
- [ ] Jira ticket updated with PR link
