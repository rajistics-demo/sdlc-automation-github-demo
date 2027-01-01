# Reading Petstore QA Results in Demos

This guide explains how to interpret QA validation results in the SDLC Automation Demo, including base-versus-head regression comparison and acceptance scenario mapping.

## Overview

The demo QA automation (`openhands-qa` label trigger) validates PR changes by running tests, capturing evidence, and reporting results. QA agents follow the approach documented in `skills/sdlc-qa/SKILL.md`: understand changed behavior, run the real software where practical, add tests only where coverage is missing, and report evidence honestly.

## Base-Versus-Head Regression Comparison

A **base-versus-head regression comparison** validates that a PR's changes don't break existing behavior while correctly implementing new behavior.

### What It Means

- **Base**: The target branch (usually `main`) before the PR's changes
- **Head**: The PR branch with the proposed changes
- **Regression**: Any existing behavior that broke as a result of the changes

### How QA Performs the Comparison

1. **Identify changed behavior** from the PR diff
2. **Run tests on the head branch** to verify:
   - New behavior works as intended (e.g., new filters, validations, features)
   - Existing behavior still works (e.g., default search, error handling, edge cases)
3. **Compare results against expectations**:
   - Tests passing on head = no regression detected
   - Tests failing on head that passed on base = regression detected
   - New tests covering the changed behavior = coverage added

### Reading the Evidence

QA reports typically show:

```markdown
QA Status: pass | fail | partial

Changed behavior tested:
- Default catalog search still excludes pending pets
- New max adoption fee filter correctly excludes pets above limit
- Invalid negative fees are rejected with clear error

Commands run:
- python3 -m pytest -q app/tests/test_pet_catalog.py

Tests added:
- test_search_pets_filters_by_max_adoption_fee_excludes_expensive
- test_search_pets_validates_negative_max_adoption_fee

Remaining risk:
- UI rendering of fee filter not yet validated with browser
```

**Interpreting the status:**

- **pass**: All changed behavior tested, no regressions, new coverage added where needed
- **partial**: Core behavior validated but gaps remain (e.g., missing browser evidence for UI changes)
- **fail**: Tests fail, regression detected, or required validation could not run

## Acceptance Scenarios and Jira Ticket Mapping

### What Are Acceptance Scenarios?

Acceptance scenarios describe the expected behavior in a structured format:

```markdown
#### Scenario: Default search excludes pending pets

- Given the Petstore catalog contains Nova (pet-103) with status="pending"
- And the catalog contains other pets with status="available"
- When a customer performs a default catalog search
- Then the results must include only pets with status="available"
- And Nova must not appear in the results
```

These scenarios live in OpenSpec-style change folders (e.g., `openspec/changes/github-issue-67-nova-pending-pet-visible/specs/catalog-availability/spec.md`) and use Given-When-Then format for clarity.

### How Scenarios Map to Jira Tickets

The story automation (`skills/sdlc-story/SKILL.md`) creates acceptance criteria from:

1. **Explicit criteria**: Checkbox lists in the Jira issue body
   ```markdown
   - [ ] Default search excludes pending pets
   - [ ] Explicit pending searches still work
   ```

2. **Inferred criteria**: Generated from the issue title when the body is sparse
   - Issue title: "Nova pending pet should not be available in default search"
   - Inferred criteria:
     - Default available-pets search excludes pending pets
     - Explicit pending-pet searches still work when status is requested
     - Focused regression tests cover pending pet exclusion

The script `skills/sdlc-story/scripts/extract_acceptance_criteria.py` performs this extraction.

### Checking if a Ticket Has Mapped Scenarios

**Method 1: Look for an OpenSpec change folder**

```bash
ls openspec/changes/ | grep -i <issue-key-or-keywords>
```

If a folder exists (e.g., `openspec/changes/github-issue-67-nova-pending-pet-visible/`), check for `specs/*/spec.md` files containing scenarios.

**Method 2: Check the PR description**

Story-to-PR automations include an "Acceptance criteria status" section:

```markdown
## Acceptance Criteria

- [x] Backend default search excludes pending pets
- [x] Frontend default search excludes pending pets
- [x] Explicit pending searches work when status="pending" is specified
- [x] Nova (pet-103) is excluded from default searches
- [x] Regression tests verify the behavior
```

Checked boxes `[x]` indicate mapped and satisfied scenarios. Unchecked boxes `[ ]` show gaps.

**Method 3: Read QA reports**

QA comments often include an "Acceptance criteria" section showing which scenarios were validated:

```markdown
Acceptance criteria:
- [x] Default search excludes pending pets (verified by test_search_pets_filters_by_species_and_status)
- [x] Pending search works when requested (verified by test_search_pets_can_find_pending_pets_when_requested)
- [ ] UI shows clear status indicators (browser evidence pending)
```

### When a Ticket Has No Mapped Scenarios

Sparse issues (title-only or brief description) may have:
- **Inferred criteria** from the title (see `extract_acceptance_criteria.py` patterns)
- **No explicit scenarios** in an OpenSpec folder yet
- **QA validation based on diff analysis** rather than pre-written scenarios

This is expected for quick fixes or documentation changes. The QA agent derives test cases from the diff itself.

## Petstore-Specific QA Contracts

The demo enforces these product rules (from `skills/sdlc-qa/SKILL.md`):

- **Default catalog search returns only available pets** — pending/adopted pets excluded unless explicitly requested
- **Pending or adopted pets cannot be adopted** — validation must reject
- **Fees use integer cents, never floats** — e.g., 2500 means $25.00
- **UI-visible changes need UI evidence** — screenshots, videos, or Playwright reports for changed controls/rendering

## Summary

**To read a base-versus-head comparison:**
1. Check the QA status (pass/fail/partial)
2. Review which behaviors were tested on the head branch
3. Confirm tests pass and cover both new features and existing behavior
4. Note any remaining risks or gaps

**To check if a Jira ticket has mapped scenarios:**
1. Look for an OpenSpec change folder matching the issue
2. Check the PR description's acceptance criteria section
3. Read QA reports for scenario validation status
4. For sparse issues, check if criteria were inferred from the title

**Key principle:** QA validates that changes work correctly without breaking what already worked, and reports honestly about what was tested and what risks remain.
