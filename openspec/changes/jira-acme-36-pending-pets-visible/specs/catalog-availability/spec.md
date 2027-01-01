# Catalog Availability Spec Delta

## ADDED Requirements

### Requirement: Empty status parameter returns only available pets

Default catalog searches and searches with empty or whitespace-only status parameters must return only available pets, never pending or adopted pets.

#### Scenario: Default search without status parameter

- Given the catalog contains pets with various statuses
- When a search is performed using the default status value
- Then only pets with status="available" are returned
- And pending pets like Nova (pet-103) are excluded

#### Scenario: Search with empty string status

- Given the catalog contains available and pending pets
- When a search is performed with status=""
- Then only pets with status="available" are returned
- And pending pets are excluded

#### Scenario: Search with whitespace-only status

- Given the catalog contains available and pending pets
- When a search is performed with status="  " (whitespace)
- Then only pets with status="available" are returned
- And pending pets are excluded

### Requirement: Explicit pending status search still works

Searches that explicitly request pending pets must continue to work for authorized use cases.

#### Scenario: Explicit pending pet search

- Given the catalog contains pending pets
- When a search is performed with status="pending"
- Then only pets with status="pending" are returned
- And Nova (pet-103) is included in results
