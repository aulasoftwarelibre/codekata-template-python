import pytest

from kata.is_even import is_even
from kata.is_true import is_true


def test_is_true() -> None:
    assert is_true() is True


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (0, True),
        (1, False),
        (2, True),
    ],
)
def test_is_even(number: int, expected: bool) -> None:
    assert is_even(number) is expected
