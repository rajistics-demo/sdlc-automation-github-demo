# Pet Catalog Status Filter Spec Delta

## ADDED Requirements

### Requirement: Default search filters to available pets only

#### Scenario: Search without status parameter

- Given the catalog contains pets with various status values
- When calling `search_pets()` with no status parameter
- Then only pets with status "available" are returned
- And pending pets like Nova (pet-103) are excluded

#### Scenario: Search with empty status string

- Given the catalog contains pets with various status values
- When calling `search_pets(status="")`  
- Then only pets with status "available" are returned
- And pending pets like Nova (pet-103) are excluded

#### Scenario: Search with explicit available status

- Given the catalog contains pets with various status values
- When calling `search_pets(status="available")`
- Then only pets with status "available" are returned
- And pending pets like Nova (pet-103) are excluded

### Requirement: Explicit pending status search still works

#### Scenario: Search for pending pets

- Given the catalog contains pets with status "pending"
- When calling `search_pets(status="pending")`
- Then only pets with status "pending" are returned
- And Nova (pet-103) is included in results
