import pytest

from advent_of_code_2026.helpers import fetch_input, load_input
from advent_of_code_2026.solutions.day5 import DAY, solve_a, solve_b, transform

TEST_INPUT = f"{DAY}_test"


@pytest.mark.parametrize(
    ("operation", "expected"),
    [
        ("[2]", 112),
        ("[*2]", 22),
        ("[/2]", 5),
        ("[1->8]", 88),
        ("[oct]", 13),
        ("[bksp]", 1),
    ],
)
def test_transform(operation: str, expected: int):
    assert transform(11, operation) == expected


def test_part_a():
    assert solve_a(load_input(TEST_INPUT)) == 4268
    assert solve_a(fetch_input(DAY)) == 22118


def test_part_b():
    assert solve_b(load_input(TEST_INPUT)) == 35332647
    assert solve_b(fetch_input(DAY))
