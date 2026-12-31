# Tasks

- [x] Create OpenSpec-style change artifacts (proposal, spec delta, design, tasks)
- [x] Validate change artifacts with validation script
- [x] Fix the status filter condition in `app/petstore_app/catalog.py`
- [x] Add regression test: `test_default_search_excludes_pending_pets()`
- [x] Add regression test: `test_species_filter_respects_default_status()`
- [x] Run focused validation: `python3 -m pytest -q app/tests/test_pet_catalog.py` - 7 passed
- [x] Run full test suite: `python3 -m pytest -q` - 11 passed
- [ ] Create draft PR with evidence and validation results
- [ ] Add `openhands-eks-demo` label to PR
- [ ] Add `openhands-eks-review` label to PR for code review handoff
- [ ] Post PR link and summary back to Jira issue ACME-45
