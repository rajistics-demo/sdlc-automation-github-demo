# Catalog Search Spec Delta

## ADDED Requirements

### Requirement: Empty status parameter returns only available pets

Default catalog search behavior must exclude pending pets even when the status parameter is provided as an empty string or whitespace-only value.

#### Scenario: Search with empty status string

- Given the catalog contains pets with various statuses (available, pending, adopted)
- When a search is performed with `status=""`
- Then only pets with `status="available"` are returned
- And pending pets are excluded from results

#### Scenario: Search with whitespace-only status

- Given the catalog contains pets with various statuses
- When a search is performed with `status="  "` (whitespace only)
- Then only pets with `status="available"` are returned
- And pending pets are excluded from results

### Requirement: Explicit status filtering continues to work

Callers must still be able to explicitly request pending pets when needed.

#### Scenario: Explicit pending status request

- Given the catalog contains a pet named "Nova" with `status="pending"`
- When a search is performed with `status="pending"`
- Then "Nova" is included in the results
- And available pets are excluded from results

#### Scenario: Default parameter uses available status

- Given the status parameter has a default value of `"available"`
- When a search is performed without specifying status
- Then only available pets are returned
- And the behavior matches an explicit `status="available"` request
