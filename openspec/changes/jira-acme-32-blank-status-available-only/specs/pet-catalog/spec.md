# Pet Catalog Spec Delta

## ADDED Requirements

### Requirement: Empty status filter returns only available pets

When the status parameter is empty or contains only whitespace, the search must return only pets with status="available", matching the default behavior.

#### Scenario: Empty string status returns available pets only

- Given the catalog contains Mochi (available), Scout (available), Pip (available), and Nova (pending)
- When a caller searches with status=""
- Then the results include Mochi, Scout, and Pip
- And the results do not include Nova

#### Scenario: Whitespace-only status returns available pets only

- Given the catalog contains pets with various statuses
- When a caller searches with status="  " (whitespace only)
- Then the results include only available pets
- And pending pets are excluded

#### Scenario: Explicit pending search still works

- Given the catalog contains Nova (pending)
- When a caller searches with status="pending"
- Then the results include Nova
- And this behavior is preserved for staff searches

## UNCHANGED Requirements

### Requirement: Default search returns available pets

The existing default parameter behavior remains: when status is not provided, it defaults to "available" and returns only available pets.

### Requirement: Explicit status filters work correctly

Explicit non-empty status values continue to filter as expected (e.g., status="pending" returns pending pets).
