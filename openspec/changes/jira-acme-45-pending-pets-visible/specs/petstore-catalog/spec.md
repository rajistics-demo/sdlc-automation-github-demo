# Petstore Catalog Spec Delta

## ADDED Requirements

### Requirement: Default catalog search must exclude pending pets

#### Scenario: Default search returns only available pets

- Given a catalog containing both available and pending pets
- When a user performs a default search (no explicit status parameter)
- Then only pets with status="available" are returned
- And pets with status="pending" are excluded

#### Scenario: Empty status parameter is treated as default

- Given a catalog containing both available and pending pets
- When a user performs a search with status=""
- Then only pets with status="available" are returned
- And the empty status is not treated as "match all statuses"

#### Scenario: Explicit pending search still works

- Given a catalog containing both available and pending pets
- When a user performs a search with status="pending"
- Then only pets with status="pending" are returned
- And pets with status="available" are excluded

#### Scenario: Species filter respects status default

- Given a catalog containing dogs with both available and pending status
- When a user searches for species="dog" without explicit status
- Then only available dogs are returned
- And pending dogs (like Nova/pet-103) are excluded
