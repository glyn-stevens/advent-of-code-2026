from advent_of_code_2026.helpers import load_input
from advent_of_code_2026.solutions.day1 import INPUT, TEST_INPUT, solve_a, solve_b


def test_part_a():
    assert solve_a(load_input(TEST_INPUT))
    assert solve_a(load_input(INPUT))

def test_part_b():
    assert solve_b(load_input(TEST_INPUT))
    assert solve_b(load_input(INPUT))



