from dupe_check.verdict import verdict


def test_small_score_is_near_dupe():
    assert verdict(1.5) == "near dupe"


def test_middle_score_is_similar():
    assert verdict(5) == "similar"


def test_big_score_is_different():
    assert verdict(15.9) == "different"