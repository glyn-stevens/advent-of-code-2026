from advent_of_code_2026.helpers import load_input

INPUT = "1"
TEST_INPUT = "1_test"


def solve() -> None:
    print("Result part a", solve_a(load_input(INPUT)))
    print("Result part b", solve_b(load_input(INPUT)))


def solve_a(input_: list[str]) -> int:
    sorted_values = _sort_by_occurance(input_)
    return sorted_values[-1] * sorted_values[-2] * sorted_values[-3]


def solve_b(input_: list[str]) -> int:
    sorted_values = _sort_by_occurance(input_)
    return sorted_values[0] * sorted_values[1] * sorted_values[2]


def _sort_by_occurance(input: list[str]):
    occurrences: dict[int, int] = {}
    for str_val in input:
        value = int(str_val)
        occurrences[value] = occurrences.get(value, 0) + 1
    return [k for k, _ in sorted(occurrences.items(), key=lambda item: item[1])]


if __name__ == "__main__":
    solve()
