from dupe_check.distance import shade_distance


def test_same_shade_is_zero():
    assert shade_distance("#C4627A", "#C4627A") == 0


def test_pink_is_closer_than_brown():
    pink = shade_distance("#C4627A", "#C86680")
    brown = shade_distance("#C4627A", "#7A4A32")
    assert pink < brown