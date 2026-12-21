# Catalog Availability Spec Delta

## ADDED Requirements

### Requirement: Default catalog shows only available pets

#### Scenario: Initial page load with no filters

- Given the petstore catalog contains pets with various status values including "available" and "pending"
- When a customer loads the catalog page with no search query or species filter
- Then only pets with status="available" are displayed
- And pets with status="pending" (such as Nova, pet-103) are excluded from the results

#### Scenario: Species filter applied to available pets

- Given the catalog contains both available and pending dogs
- When a customer filters by species="dog" with no status override
- Then only available dogs are shown (Scout, pet-101)
- And pending dogs (Nova, pet-103) are excluded

#### Scenario: Name search for a pending pet

- Given Nova (pet-103) has status="pending"
- When a customer searches for pet name "nova"
- Then no results are returned
- And an empty state message is displayed indicating no available pets match the search

### Requirement: Backend search API defaults to available status

#### Scenario: Default backend search call

- Given the backend `search_pets()` function with default parameters
- When called without an explicit status parameter
- Then the status parameter defaults to "available"
- And only pets with status="available" are returned

### Requirement: Backend prevents adoption of non-available pets

#### Scenario: Attempt to adopt a pending pet via backend API

- Given Nova (pet-103) has status="pending"
- When `create_adoption_order()` is called with pet_id="pet-103"
- Then a ValueError is raised with message "pet is not available for adoption"
- And no adoption order is created
