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
    """Regression test: default search must not return pending pets."""
    results = search_pets()

    pet_ids = [pet.id for pet in results]
    assert "pet-103" not in pet_ids, "Nova (pet-103) is pending and should not appear in default search"
    assert len(results) == 3, "Only 3 available pets should be returned"


def test_species_search_excludes_pending_pets() -> None:
    """Regression test: species filter must not return pending pets without explicit status."""
    results = search_pets(species="dog")

    assert len(results) == 1, "Only Scout should be returned when searching for dogs"
    assert results[0].id == "pet-101", "Scout (pet-101) is the only available dog"
    assert results[0].name == "Scout"


def test_pending_pet_nova_not_in_default_results() -> None:
    """Regression test for ACME-19: Nova specifically must not appear in available catalog."""
    results = search_pets()

    names = [pet.name for pet in results]
    assert "Nova" not in names, "Nova has status='pending' and must not appear in default search"
    assert "Mochi" in names
    assert "Scout" in names
    assert "Pip" in names
