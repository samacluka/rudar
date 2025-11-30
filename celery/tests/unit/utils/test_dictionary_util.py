from types import SimpleNamespace

from app.utils.dictionary_util import group_by_fk, map_by_id


def test_map_by_id_returns_lookup():
    items = [
        SimpleNamespace(id=1, name="alpha"),
        SimpleNamespace(id=2, name="beta"),
    ]

    result = map_by_id(items)

    assert result[1].name == "alpha"
    assert result[2].name == "beta"
    assert len(result) == 2


def test_group_by_fk_groups_items():
    items = [
        SimpleNamespace(owner_id=1, value="first"),
        SimpleNamespace(owner_id=1, value="second"),
        SimpleNamespace(owner_id=2, value="third"),
    ]

    grouped = group_by_fk(items, "owner_id")

    assert list(grouped.keys()) == [1, 2]
    assert [item.value for item in grouped[1]] == ["first", "second"]
    assert [item.value for item in grouped[2]] == ["third"]
    grouped[3]  # defaultdict should create empty list lazily
    assert grouped[3] == []
