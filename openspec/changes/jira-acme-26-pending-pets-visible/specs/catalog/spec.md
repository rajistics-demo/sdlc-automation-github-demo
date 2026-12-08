# Catalog Spec Delta

## ADDED Requirements

### Requirement: Default search returns only available pets

The catalog search must enforce available-only filtering when the default status parameter is used or when status is not explicitly provided.

#### Scenario: Default search with no status parameter

- Given the catalog contains pets with various statuses (available, pending, adopted)
- When a user calls `search_pets()` with no status argument
- Then only pets with `status="available"` are returned
- And pending pets like Nova (pet-103) are excluded

#### Scenario: Default search with species filter

- Given the catalog contains dogs with available and pending statuses
- When a user calls `search_pets(species="dog")` with no status argument
- Then only available dogs are returned (Scout, pet-101)
- And pending dogs like Nova (pet-103) are excluded

### Requirement: Empty status parameter must not bypass filter

The catalog search must apply status filtering even when an empty string is explicitly passed as the status parameter.

#### Scenario: Search with empty status string

- Given the catalog contains pets with available and pending statuses
- When a user calls `search_pets(status="")` with an explicit empty string
- Then no pets are returned (empty string does not match any valid status)
- And the filter is not bypassed

### Requirement: Explicit pending status queries remain supported

Operations and support workflows must be able to explicitly query for pending pets.

#### Scenario: Explicit pending pet query

- Given the catalog contains pending pets like Nova (pet-103)
- When an operations user calls `search_pets(status="pending")`
- Then only pending pets are returned
- And available pets are excluded

## UNCHANGED Requirements

- Species filtering continues to work
- Tag filtering continues to work
- Name query filtering continues to work
- Max results validation (1-50 range) remains enforced
- Case-insensitive matching behavior is preserved
