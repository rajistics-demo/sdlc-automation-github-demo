# Catalog Search Spec Delta

## ADDED Requirements

### Requirement: Status filter must not be bypassable with empty strings

The catalog search status parameter must enforce filtering even when called with edge-case inputs like empty strings or whitespace-only values.

#### Scenario: Default search returns only available pets

- Given the catalog contains both available and pending pets
- When a search is performed with default parameters
- Then only pets with status="available" are returned

#### Scenario: Explicit empty string status does not bypass filter

- Given the catalog contains both available and pending pets  
- When a search is performed with status=""
- Then only pets with status="available" are returned (default behavior)

#### Scenario: Explicit available status search excludes pending pets

- Given the catalog contains both available and pending pets
- When a search is performed with status="available"
- Then only pets with status="available" are returned
- And pending pets are excluded

#### Scenario: Explicit pending status search can find pending pets

- Given the catalog contains both available and pending pets
- When a search is performed with status="pending"
- Then only pets with status="pending" are returned
- And available pets are excluded

## UNCHANGED Requirements

### Requirement: Search supports species, tag, and name filtering

The existing filtering behavior for species, tags, and name queries remains unchanged.

### Requirement: Adoption validation rejects non-available pets

The adoption order creation already correctly validates pet availability and continues to work as designed.
