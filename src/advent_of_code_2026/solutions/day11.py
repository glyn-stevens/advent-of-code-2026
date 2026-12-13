from typing import Callable
import regex_spm  # type: ignore[import-untyped]

from advent_of_code_2026.helpers import fetch_input

DAY = 11
INIT_NUM = 2026


def solve() -> None:
    input_ = fetch_input(DAY)
    print("Result part a", solve_a(input_))
    print("Result part b", solve_b(input_))


def solve_a(input_: list[str]) -> int:
    instructions = [parse(line) for line in input_]
    return 1


def solve_b(input_: list[str]) -> int:
    return 1


def parse(line: str) -> Callable[[int], int]:
    strip = line.removeprefix("acc = ")
    match regex_spm.search_in(strip):
        case r"acc \+ (\-?\d+)\n" as m:
            return lambda acc : acc + int(m[1])
        case r"(\-?\d+) - acc\n" as m:
            return lambda acc : int(m[1]) - acc
        case r"(\-?\d+) - acc if acc (>?<?) (\-?\d+)" as m:

            return
        case _:
            return lambda a: a

def operator_func(operator: str, ) -> Callable[[int], int]:
    def fun(acc: int) -> int:
        if m[2] == ">":

        elif m[2] == "<":

        else:
            raise ValueError(f"Unexpected operator match {m[2]=}")

if __name__ == "__main__":
    solve()
