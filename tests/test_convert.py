import pytest
from dupe_check.convert import hex_to_rgb

def test_hex_to_rgb():
    assert hex_to_rgb("#C4627A") == (196, 98, 122)

def test_rejects_short_code():
    with pytest.raises(ValueError):
        hex_to_rgb("#FFF")

        