from advent_of_code_2026.helpers import load_input
from advent_of_code_2026.solutions.day2 import INPUT, TEST_INPUT, solve_a, solve_b


def test_part_a():
    assert solve_a(load_input(TEST_INPUT)) == 11
    assert solve_a(load_input(INPUT)) == 3559

def test_part_b():
    assert solve_b(["vrvbvg"]) == 33
    assert solve_b(load_input(INPUT)) == 5833



