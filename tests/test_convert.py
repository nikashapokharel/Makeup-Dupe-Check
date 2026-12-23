import pytest
from dupe_check.convert import hex_to_rgb
from dupe_check.convert import rgb_to_lab

def test_hex_to_rgb():
    assert hex_to_rgb("#C4627A") == (196, 98, 122)

def test_rejects_short_code():
    with pytest.raises(ValueError):
        hex_to_rgb("#FFF")

# check that rgb_to_lab converts white correctly
def test_white_is_lightest():
    lab = rgb_to_lab((255, 255, 255))
    assert lab.lab_l == pytest.approx(100, abs=0.1)

def test_black_is_darkest():
    lab = rgb_to_lab((0, 0, 0))
    assert lab.lab_l == pytest.approx(0, abs=0.1)

