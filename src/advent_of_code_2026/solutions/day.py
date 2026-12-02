from advent_of_code_2026.helpers import load_input

DAY=2
INPUT = str(DAY)
TEST_INPUT = f"{DAY}_test"


def solve() -> None:
    print("Result part a", solve_a(load_input(INPUT)))
    print("Result part b", solve_b(load_input(INPUT)))


def solve_a(input_: list[str]) -> int:
    return 1

def solve_b(input_: list[str]) -> int:
    return 1


if __name__ == "__main__":
    solve()
