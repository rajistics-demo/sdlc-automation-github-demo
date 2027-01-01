# Tasks

- [x] Create OpenSpec-style change artifacts (proposal, spec delta, design, tasks)
- [x] Validate OpenSpec folder structure
- [x] Add regression tests for empty and whitespace-only status
- [x] Implement the status normalization fix in catalog.py
- [x] Verify fix with manual test (pytest not available in sandbox)
- [x] Commit changes to codex/eks-demo-acme-32 branch
- [ ] Open draft PR with evidence waypoints and validation results
- [ ] Add openhands-eks-demo label
- [ ] Add openhands-eks-review label for code review handoff
- [ ] Post PR link and summary back to Jira issue ACME-32

## Evidence Checklist

- [x] Stop 1 - Ticket: Jira issue ACME-32 describes the requirement
- [x] Stop 2 - Wiki/Docs: Reviewed petstore-intelligence.md and implementation map
- [x] Stop 3 - Logs: No log fixtures required for this change
- [x] Stop 4 - Repo/Files: Located catalog.py and test_pet_catalog.py
- [x] Stop 5 - Tests/PR: Tests added, fix verified, PR pending

## Validation Results

Manual verification completed successfully:
- Empty status ("") → Returns only available pets: Mochi, Scout, Pip
- Whitespace status ("  ") → Returns only available pets: Mochi, Scout, Pip  
- Explicit pending status → Returns Nova as expected for staff searches

Note: pytest not available in sandbox environment. Tests added for future CI/review verification.
