import collections
from itertools import pairwise

from advent_of_code_2026.helpers import load_input

DAY = 2
INPUT = str(DAY)
TEST_INPUT = f"{DAY}_test"


def solve() -> None:
    print("Result part a", solve_a(load_input(INPUT)))
    print("Result part b", solve_b(load_input(INPUT)))


PATTERN = "roygbv"


def solve_a(input_: list[str]) -> int:
    positions_to_travel_between = "r" + input_[0]
    total_distance = 0
    for from_, to in pairwise(positions_to_travel_between):
        travel = PATTERN.index(to) - PATTERN.index(from_)
        if travel <= 0:
            travel += 6
        total_distance += travel
    return total_distance


def solve_b(input_: list[str]) -> int:
    counts = collections.Counter(input_[0])
    program_for_longest_travel = ""
    for char in "rvbgyo":
        program_for_longest_travel += char * counts.get(char, 0)
    return solve_a([program_for_longest_travel])


if __name__ == "__main__":
    solve()
