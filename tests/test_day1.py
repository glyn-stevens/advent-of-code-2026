from advent_of_code_2026.helpers import load_input
from advent_of_code_2026.solutions.day1 import INPUT, TEST_INPUT, solve_a, solve_b


def test_part_a():
    assert solve_a(load_input(TEST_INPUT)) == 186276
    assert solve_a(load_input(INPUT)) == 183804900

def test_part_b():
    assert solve_b(load_input(TEST_INPUT)) == 193050
    assert solve_b(load_input(INPUT)) == 205555632



