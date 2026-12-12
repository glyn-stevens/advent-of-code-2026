from advent_of_code_2026.solutions.day8 import (
    INPUT_A,
    INPUT_B,
    TEST_INPUT_A,
    TEST_INPUT_B,
    solve_a,
    solve_b,
)


def test_part_a():
    assert solve_a(TEST_INPUT_A) == "dceacbed"
    assert solve_a(INPUT_A) == "hgtdcwscvstdcvhg"


def test_part_b():
    assert solve_b(TEST_INPUT_B) == "edebcaac"
    assert solve_b(INPUT_B) == "tsvcwshgcdcwshgt"
