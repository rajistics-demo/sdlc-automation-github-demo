# Tasks: Fix Unavailable Pets Bug

## Implementation Tasks

- [x] Create OpenSpec change artifacts
- [x] Reproduce the bug with a failing test
- [x] Fix status filter logic in `catalog.py`
- [x] Add regression test for empty status
- [x] Verify fix works correctly
- [x] Run manual validation

## Validation Tasks

- [x] Manual verification: Empty status now returns only available pets
- [x] Verified default behavior unchanged
- [x] Verified explicit pending search still works
- [ ] Run pytest when available in environment
- [ ] UI smoke test (if runtime supports)

## Review Tasks

- [ ] Open draft PR with fix
- [ ] Add `openhands-eks-demo` label
- [ ] Add `openhands-eks-review` label for code review handoff
- [ ] Post results to Jira issue ACME-20

## Human Gates

- [ ] PR review by human reviewer
- [ ] Merge approval
- [ ] Deployment decision
