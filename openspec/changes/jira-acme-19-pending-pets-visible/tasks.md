# Tasks

## Implementation

- [x] Create OpenSpec-style change artifacts
- [x] Review backend catalog filtering logic
- [x] Review UI filtering logic
- [x] Review adoption validation logic
- [x] Add regression tests for pending pet exclusion
- [ ] Open draft PR with evidence waypoints

## Validation

- [x] Validate OpenSpec artifacts with `python3 skills/sdlc-story/scripts/validate_open_spec.py`
- [x] Review UI code matches backend filtering behavior
- [ ] Run `python3 -m pytest -q app/tests/test_pet_catalog.py` (pytest not available in automation sandbox; tests will run in CI)
- [ ] Run `python3 -m pytest -q app/tests/test_adoptions.py` (pytest not available in automation sandbox; tests will run in CI)

## Documentation

- [ ] Document evidence waypoints in PR description
- [ ] Link OpenSpec change folder in PR
- [ ] Post summary to Jira issue ACME-19
- [ ] Include OpenHands conversation link

## Handoff

- [ ] Add `openhands-eks-demo` label to PR
- [ ] Add `openhands-eks-review` label as final handoff
- [ ] Update Jira issue with PR link and status

## Human Gates

- **Scope approval**: ⏳ Pending (implementation ready for review)
- **Review approval**: ⏳ Pending (awaits code review conversation)
- **Merge approval**: ⏳ Pending (requires maintainer approval)
- **Deployment approval**: ⏳ Pending (requires operations approval)
