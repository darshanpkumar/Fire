import pytest
from app.utils import clean_text, avg_score, is_pass


def test_clean_text():
    assert clean_text("Hello World") == "helloworld"
    assert clean_text("  DARSHAN . ") == "darshan."
    assert clean_text("") == ""


def test_avg_score():
    assert avg_score([1, 2, 3, 4, 5]) == 3.0
    assert avg_score([10, 20]) == 15.0
    with pytest.raises(ZeroDivisionError):
        avg_score([])


@pytest.mark.parametrize("score, expected", [
    (40, True),   # Exact boundary
    (85, True),   # Normal pass
    (39, False),  # Just below passing
    (0, False),   # Zero score
])
def test_is_pass(score, expected):
    assert is_pass(score) is expected
