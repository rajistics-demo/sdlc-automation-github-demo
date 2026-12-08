import pytest

from petstore_app.catalog import search_pets


def test_search_pets_filters_by_species_and_status() -> None:
    results = search_pets(species="dog")

    assert [pet.id for pet in results] == ["pet-101"]


def test_search_pets_can_find_pending_pets_when_requested() -> None:
    results = search_pets(species="dog", status="pending")

    assert [pet.name for pet in results] == ["Nova"]


def test_search_pets_filters_by_tag() -> None:
    results = search_pets(tag="indoor")

    assert [pet.name for pet in results] == ["Mochi", "Pip"]


@pytest.mark.parametrize("max_results", [0, 51])
def test_search_pets_validates_max_results(max_results: int) -> None:
    with pytest.raises(ValueError, match="max_results"):
        search_pets(max_results=max_results)


def test_default_search_excludes_pending_pets() -> None:
    """Regression test for ACME-26: pending pets must not appear in default search."""
    results = search_pets()
    
    pet_ids = [pet.id for pet in results]
    assert "pet-103" not in pet_ids, "Nova (pet-103) is pending and should not appear in default search"
    assert "pet-101" in pet_ids, "Scout (pet-101) is available and should appear"


def test_species_filter_with_default_status_excludes_pending() -> None:
    """Regression test for ACME-26: pending pets must not appear in species-filtered search."""
    results = search_pets(species="dog")
    
    assert [pet.id for pet in results] == ["pet-101"], "Only Scout (available dog) should be returned, not Nova (pending dog)"


def test_empty_status_does_not_bypass_filter() -> None:
    """Regression test for ACME-26: empty status string must not bypass the status filter."""
    results = search_pets(status="")
    
    assert len(results) == 0, "Empty status should not match any pets"
