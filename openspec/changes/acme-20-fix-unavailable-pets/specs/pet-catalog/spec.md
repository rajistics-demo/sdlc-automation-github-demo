# Pet Catalog Spec Delta

## ADDED Requirements

### Requirement: Empty status parameter must use default filter

The `search_pets()` function must apply the default status filter ("available") when an empty status string is provided, preventing pending pets from appearing in default search results.

#### Scenario: Default search excludes pending pets

- Given the catalog contains pets with status="available" and status="pending"
- When `search_pets()` is called with default parameters
- Then only pets with status="available" are returned

#### Scenario: Empty status parameter uses default filter

- Given the catalog contains available pets (Mochi, Scout, Pip) and a pending pet (Nova)
- When `search_pets(status="")` is called with an empty status string
- Then only available pets are returned (Mochi, Scout, Pip)
- And the pending pet Nova is excluded from results

#### Scenario: Explicit pending search remains functional

- Given the catalog contains a pending pet named Nova
- When `search_pets(status="pending")` is called
- Then only pets with status="pending" are returned
- And Nova appears in the results
