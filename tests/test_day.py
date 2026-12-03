from advent_of_code_2026.helpers import load_input, fetch_input
from advent_of_code_2026.solutions.day3 import DAY, solve_a, solve_b

TEST_INPUT = f"{DAY}_test"


def test_part_a():
    assert solve_a(load_input(TEST_INPUT))
    assert solve_a(fetch_input(DAY))

def test_part_b():
    assert solve_b(load_input(TEST_INPUT))
    assert solve_b(fetch_input(DAY))



