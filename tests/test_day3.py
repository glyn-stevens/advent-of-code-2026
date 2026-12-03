
from advent_of_code_2026.helpers import fetch_input, load_input
from advent_of_code_2026.solutions.day3 import DAY, solve_a, solve_b

TEST_INPUT = f"{DAY}_test"


def test_part_a():
    assert solve_a(load_input(TEST_INPUT)) == 1
    assert solve_a(fetch_input(DAY)) == 364


def test_part_b():
    assert solve_b(load_input(TEST_INPUT)) == 5
    assert solve_b(fetch_input(DAY))


def test_part_b_more_cases():
    input_ = """#...#
.....
.....
.....
#...#"""
    assert solve_b(input_.splitlines()) == 1


def test_part_b_moreee():
    input_ = """....#..
.......
#......
.......
......#
.......
..#...."""
    assert solve_b(input_.splitlines()) == 1


def test_part_b_moree():
    input_ = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""
    assert solve_b(input_.splitlines()) == 6
