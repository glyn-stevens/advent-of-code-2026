from itertools import zip_longest

from advent_of_code_2026.helpers import fetch_input

DAY = 4

WILD = "?"


def free(char: str | None) -> bool:
    return char is None or char == WILD


def solve() -> None:
    input_ = fetch_input(DAY)
    print("Result part a", solve_a(input_))
    print("Result part b", solve_b(input_))


def amalgamate(pattern_a: str, pattern_b: str) -> str | None:
    joint_pattern = ""
    for char_a, char_b in zip_longest(pattern_a, pattern_b):
        if char_a == char_b or free(char_a):
            joint_pattern += char_b or WILD
        elif free(char_b):
            joint_pattern += char_a or WILD
        else:
            return None
    return joint_pattern


def smallest_repeating_sequence(line: str) -> str:
    sequence = line.strip().strip(WILD)
    if not sequence:
        return WILD
    for pattern_length in range(1, len(sequence) + 1):
        pattern: str = sequence[0:pattern_length]
        remaining = sequence[pattern_length:]
        while remaining:
            if not (candidate := amalgamate(pattern, remaining[0:pattern_length])):
                break
            pattern = candidate
            remaining = remaining[pattern_length:]
        if not remaining:
            return pattern
    raise ValueError


def solve_a(input_: list[str]) -> int:
    return sum([len(smallest_repeating_sequence(line)) for line in input_])


def solve_b(input_: list[str]) -> int:
    return len(smallest_repeating_sequence("".join([i.strip() for i in input_])))


if __name__ == "__main__":
    solve()
