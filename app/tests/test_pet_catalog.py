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


def test_search_pets_treats_empty_status_as_available() -> None:
    """Empty status string should return only available pets, not pending."""
    results = search_pets(status="")

    result_names = [pet.name for pet in results]
    assert "Mochi" in result_names
    assert "Scout" in result_names
    assert "Pip" in result_names
    assert "Nova" not in result_names, "Pending pet Nova should not appear with empty status"


def test_search_pets_treats_whitespace_status_as_available() -> None:
    """Whitespace-only status should return only available pets."""
    results = search_pets(status="   ")

    result_names = [pet.name for pet in results]
    assert "Mochi" in result_names
    assert "Scout" in result_names
    assert "Pip" in result_names
    assert "Nova" not in result_names, "Pending pet Nova should not appear with whitespace status"
