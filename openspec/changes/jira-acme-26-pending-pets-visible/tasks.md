# Tasks: Fix Pending Pets Visible in Available Catalog

## Artifact Creation

- [x] Create OpenSpec change folder: `openspec/changes/jira-acme-26-pending-pets-visible/`
- [x] Write proposal.md
- [x] Write design.md
- [x] Write specs/catalog/spec.md
- [x] Write tasks.md (this file)

## Implementation

- [ ] Fix catalog.py line 50 to remove truthy check on normalized_status
- [ ] Add regression test for default search excluding pending pets
- [ ] Add regression test for explicit empty status parameter
- [ ] Add regression test for species filter with default status

## Validation

- [ ] Run catalog tests: `python3 -m pytest -q app/tests/test_pet_catalog.py`
- [ ] Run all tests: `python3 -m pytest -q`
- [ ] Verify existing tests still pass
- [ ] Verify new tests fail on original code and pass after fix

## Pull Request

- [ ] Commit changes with clear message
- [ ] Push branch to origin
- [ ] Open draft PR with:
  - Title: "ACME-26: Fix pending pets visible in available catalog"
  - Link to Jira issue
  - Link to OpenSpec artifacts
  - Validation results
  - Evidence waypoints
- [ ] Add label: openhands-eks-demo
- [ ] Add label: openhands-eks-review (final handoff to code review)

## Jira Update

- [ ] Post PR link and validation summary to ACME-26
- [ ] Include OpenHands conversation link
- [ ] Note human approval gates

## Human Gates

- [ ] Scope approval: Pending - awaiting confirmation this is the right fix
- [ ] Code review: Pending - will be triggered by openhands-eks-review label
- [ ] PR merge approval: Required before merge
- [ ] Deployment approval: Required before production deployment
