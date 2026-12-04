# Catalog Spec Delta

## ADDED Requirements

### Requirement: Empty status parameter must not bypass availability filter

When the status parameter is provided as an empty string, the catalog search must still apply the default availability filter and exclude pending pets.

#### Scenario: Search with empty status string excludes pending pets

- Given a catalog with available pets (Mochi, Scout, Pip) and a pending pet (Nova)
- When a user searches with `search_pets(status="")`
- Then only available pets are returned (Nova is excluded)

#### Scenario: Default search without status parameter excludes pending pets

- Given a catalog with available pets (Mochi, Scout, Pip) and a pending pet (Nova)
- When a user searches with `search_pets()` (no status parameter)
- Then only available pets are returned (Nova is excluded)

#### Scenario: Explicit pending status request shows pending pets

- Given a catalog with available pets (Mochi, Scout, Pip) and a pending pet (Nova)
- When a user searches with `search_pets(status="pending")`
- Then only pending pets are returned (Nova is included)

## MODIFIED Requirements

### Requirement: Status filter must validate non-empty values

The existing status filter logic must be updated to handle empty strings correctly, treating them as requiring the default "available" filter rather than bypassing the filter entirely.
