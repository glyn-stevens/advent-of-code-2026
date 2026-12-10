from advent_of_code_2026.helpers import fetch_input, load_input
from advent_of_code_2026.solutions.day7 import DAY, Coord, solve_a, solve_b

TEST_INPUT = f"{DAY}_test"


def test_part_a():
    assert solve_a(load_input(TEST_INPUT)) == Coord(10185, 13797)
    assert solve_a(fetch_input(DAY)) == Coord(x=15589, y=12211)


def test_part_b():
    assert solve_b(fetch_input(DAY)) == Coord(15026, 12341)
