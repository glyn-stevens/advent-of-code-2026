from advent_of_code_2026.helpers import fetch_input, load_input
from advent_of_code_2026.solutions.day4 import DAY, solve_a, solve_b

TEST_INPUT = f"{DAY}_test"
TEST_INPUT_B = f"{DAY}b_test"


def test_part_a():
    assert solve_a(load_input(TEST_INPUT)) == 16
    assert solve_a(fetch_input(DAY)) == 7990


def test_part_b():
    assert solve_b(load_input(TEST_INPUT_B)) == 16
    assert solve_b(fetch_input(DAY)) == 1729
