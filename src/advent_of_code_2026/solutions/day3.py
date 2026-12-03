from advent_of_code_2026.helpers import fetch_input

DAY = 3


def solve() -> None:
    input_ = fetch_input(DAY)
    print("Result part a", solve_a(input_))
    print("Result part b", solve_b(input_))


def _is_tree(char: str) -> bool:
    return char == "#"


def _number_squares_with_top_left_at(x: int, y: int, grid: list[str]):
    max_possible_side_length = min([len(grid) - y, len(grid[0]) - x])
    return sum(
        [
            _has_square_of_trees(x, y, side, grid)
            for side in range(1, max_possible_side_length)
        ]
    )


def _has_square_of_trees(x: int, y: int, side_length: int, grid: list[str]) -> bool:
    try:
        return (
            _is_tree(grid[y][x])
            and _is_tree(grid[y][x + side_length])
            and _is_tree(grid[y + side_length][x + side_length])
            and _is_tree(grid[y + side_length][x])
        )
    except IndexError:
        return False


def solve_a(input_: list[str]) -> int:
    squares = 0
    for y, line in enumerate(input_):
        for x, cell in enumerate(line):
            if _is_tree(cell):
                squares += _number_squares_with_top_left_at(x, y, input_)
    return squares


def _number_squares_any_angle_with_top_left_at(x: int, y: int, grid: list[str]):
    max_possible_side_length = max([len(grid) - y, len(grid[0]) - x])
    return sum(
        [
            _num_squares_of_trees_any_angle(x, y, side, grid)
            for side in range(1, max_possible_side_length)
        ]
    )


def _in_bounds_and_has_tree(x: int, y: int, grid: list[str]) -> bool:
    return 0 <= y <= len(grid) and 0 <= x <= len(grid[0]) and _is_tree(grid[y][x])


def _num_squares_of_trees_any_angle(
    x: int, y: int, side_length: int, grid: list[str]
) -> int:
    num = 0
    for skew in range(-side_length, side_length):
        try:
            if (
                _is_tree(grid[y][x])
                and _in_bounds_and_has_tree(x + side_length, y - skew, grid)
                and _in_bounds_and_has_tree(x + skew, y + side_length, grid)
                and _in_bounds_and_has_tree(
                    x + side_length + skew, y + side_length - skew, grid
                )
            ):
                num += 1
        except IndexError:
            continue
    return num


def solve_b(input_: list[str]) -> int:
    squares = 0
    for y, line in enumerate(input_):
        for x, cell in enumerate(line):
            if _is_tree(cell):
                squares += _number_squares_any_angle_with_top_left_at(x, y, input_)
    return squares


if __name__ == "__main__":
    solve()
