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


def test_search_pets_with_empty_status_should_not_return_all_pets() -> None:
    """
    Regression test for ACME-24: customers seeing unavailable pets.
    When status is explicitly set to empty string, should return only available pets by default,
    not all pets including pending ones.
    """
    results = search_pets(status="")

    # Should only return available pets, not pending ones like Nova (pet-103)
    pet_ids = [pet.id for pet in results]
    assert "pet-103" not in pet_ids, "Pending pet Nova should not be returned when status filter is empty"
    assert "pet-100" in pet_ids  # Mochi (available)
    assert "pet-101" in pet_ids  # Scout (available)
    assert "pet-102" in pet_ids  # Pip (available)
