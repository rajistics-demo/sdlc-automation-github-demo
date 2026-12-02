# Catalog Spec Delta

## ADDED Requirements

### Requirement: Default pet search returns only available pets

#### Scenario: Search with default status parameter

- Given the catalog contains both available and pending pets
- When a caller invokes `search_pets()` without specifying status
- Then only pets with `status="available"` are returned

#### Scenario: Search with empty status parameter

- Given the catalog contains both available and pending pets
- When a caller invokes `search_pets(status="")` with an empty status string
- Then only pets with `status="available"` are returned

#### Scenario: Search with explicit pending status

- Given the catalog contains both available and pending pets
- When a caller invokes `search_pets(status="pending")`
- Then only pets with `status="pending"` are returned

## UNCHANGED Requirements

### Requirement: Pending pets can be shown when explicitly requested

This requirement remains unchanged - explicit status filters continue to work as designed.
