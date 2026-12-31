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
    """Regression test for ACME-45: default search must exclude pending pets."""
    results = search_pets()

    pet_ids = [pet.id for pet in results]
    assert "pet-103" not in pet_ids, "Nova (pet-103, pending) should not appear in default search"
    assert "pet-100" in pet_ids, "Mochi (pet-100, available) should appear in default search"
    assert "pet-101" in pet_ids, "Scout (pet-101, available) should appear in default search"


def test_species_filter_respects_default_status() -> None:
    """Regression test for ACME-45: species filter must respect default status=available."""
    results = search_pets(species="dog")

    pet_names = [pet.name for pet in results]
    assert "Scout" in pet_names, "Scout (available dog) should be in results"
    assert "Nova" not in pet_names, "Nova (pending dog) should not be in default search"
    assert len(pet_names) == 1, "Only one available dog should be returned"
