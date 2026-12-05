import regex_spm  # type: ignore[import-untyped]

from advent_of_code_2026.helpers import fetch_input

DAY = 5


def solve() -> None:
    input_ = fetch_input(DAY)
    print("Result part a", solve_a(input_))
    print("Result part b", solve_b(input_))


def solve_a(input_: list[str]) -> int:
    operations = input_[0].split()
    results = {0}
    for _ in range(3):
        previous_results = results.copy()
        for current in previous_results:
            for op in operations:
                results.add(transform(current, op))
    return sum(results)


def transform(current: int, operation: str) -> int:
    try:
        match regex_spm.fullmatch_in(operation.strip("[]")):
            case r"\d" as m:
                return current * 10 + int(m[0])
            case r"\*(\d)" as m:
                return current * int(m[1])
            case r"/(\d)" as m:
                return current // int(m[1])
            case r"(\d)->(\d)" as m:
                return int(str(current).replace(m[1], m[2]))
            case r"oct":
                return int(oct(current)[2:])
            case r"bksp":
                if 0 <= current < 10:
                    return 0
                return int(str(current)[:-1])
    except ValueError:
        pass
    return current


def solve_b(input_: list[str]) -> int:
    operations = input_[0].split()
    visited = {0}
    queue = list(visited)
    while queue:
        current = queue.pop()
        for op in operations:
            candidate = transform(current, op)
            if candidate < 10_000 and candidate not in visited:
                visited.add(candidate)
                queue.append(candidate)
    return sum(visited)


if __name__ == "__main__":
    solve()
