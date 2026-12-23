from dupe_check.stash import closest_shade


def test_finds_the_closest_pink():
    stash = ["#7A4A32", "#C86680", "#000000"]
    assert closest_shade("#C4627A", stash) == "#C86680"


def test_empty_stash_returns_none():
    assert closest_shade("#C4627A", []) is None