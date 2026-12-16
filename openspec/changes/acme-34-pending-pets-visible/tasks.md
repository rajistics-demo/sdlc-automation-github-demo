# Tasks

## OpenSpec Artifacts
- [x] Create OpenSpec-style change folder
- [x] Write proposal.md with evidence waypoints
- [x] Write design.md with implementation approach
- [x] Write spec delta with acceptance criteria

## Investigation
- [x] Read Jira issue ACME-34
- [x] Check wiki docs: `docs/wiki/petstore-catalog-availability.md`
- [x] Check logs: `docs/logs/pending-pet-visible.ndjson`
- [x] Reproduce the bug: confirmed `search_pets(status="")` returns pending pets
- [x] Identify root cause: empty string bypasses status filter

## Implementation
- [ ] Fix `app/petstore_app/catalog.py` to handle empty status correctly
- [ ] Add regression test for empty status string case
- [ ] Verify existing tests still pass

## Validation
- [ ] Run focused catalog tests
- [ ] Run full test suite
- [ ] Validate OpenSpec artifacts with validation script

## Delivery
- [ ] Open draft PR with evidence and validation results
- [ ] Add `openhands-eks-demo` label
- [ ] Add `openhands-eks-review` label as final handoff
- [ ] Post PR link and summary to Jira issue ACME-34
