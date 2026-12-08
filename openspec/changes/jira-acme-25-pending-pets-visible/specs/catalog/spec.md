# Catalog Search Spec Delta

## ADDED Requirements

### Requirement: Empty status parameter must default to available pets only

#### Scenario: Search with empty status string returns only available pets

- Given the catalog contains pets with status "available" and "pending"
- When a user calls `search_pets(status="")`
- Then only pets with status="available" are returned
- And pending pets are excluded from results

#### Scenario: Search by species with empty status returns only available pets of that species

- Given the catalog contains Scout (dog, available) and Nova (dog, pending)
- When a user calls `search_pets(species="dog", status="")`
- Then only Scout is returned
- And Nova is excluded despite matching the species filter

## UNCHANGED Requirements

### Requirement: Explicit status filtering continues to work

#### Scenario: Explicit pending status search returns pending pets

- Given the catalog contains Nova (dog, pending)
- When a user calls `search_pets(species="dog", status="pending")`
- Then Nova is returned

#### Scenario: Default status parameter returns available pets

- Given the catalog contains available and pending pets
- When a user calls `search_pets()` without status parameter
- Then only available pets are returned
