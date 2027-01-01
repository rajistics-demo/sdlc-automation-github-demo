# Catalog Availability Spec Delta

## ADDED Requirements

### Requirement: Default search must exclude pending pets

#### Scenario: Empty search returns only available pets

- Given the catalog contains both available and pending pets
- When a customer performs a search with no filters
- Then only pets with `status="available"` are returned
- And pending pets like Nova (pet-103) are not visible

#### Scenario: Species filter with available and pending matches

- Given Nova (pet-103) is a pending dog
- And Scout (pet-101) is an available dog  
- When a customer searches for dogs without specifying status
- Then only Scout appears in results
- And Nova does not appear

#### Scenario: Explicit pending status search (support tool)

- Given Nova (pet-103) is a pending dog
- When support explicitly searches with `status="pending"`
- Then Nova appears in results
- And this search is only available through support tools, not customer UI

### Requirement: UI must match backend filtering behavior

#### Scenario: UI renders only available pets

- Given the pets array includes Nova with `status="pending"`
- When the UI renders the results list
- Then Nova is filtered out by the status check
- And only available pets are displayed to customers

#### Scenario: Adoption flow validates availability

- Given a customer somehow obtains a pending pet's ID
- When they attempt to create an adoption order
- Then the backend validates `pet.status == "available"`
- And rejects the order with an error message
