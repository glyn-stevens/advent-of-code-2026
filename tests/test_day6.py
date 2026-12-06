from advent_of_code_2026.helpers import fetch_input, load_input
from advent_of_code_2026.solutions.day6 import DAY, Coord, solve_a, solve_b

TEST_INPUT = f"{DAY}_test"


def test_part_a():
    assert solve_a(load_input(TEST_INPUT)) == 6
    assert solve_a(fetch_input(DAY)) == 1492


def test_part_b():
    assert solve_b(load_input(TEST_INPUT)) == Coord(12, 22)
    assert solve_b(fetch_input(DAY)) == Coord(46, 48)
