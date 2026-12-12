import dataclasses
import math


@dataclasses.dataclass(frozen=True)
class Input:
    seed: str
    word_start: int
    word_length: int


INPUT_A = Input("hwsvcdtg", 1510, 16)
INPUT_B = Input("hwsvcdtg", 1510 + 100000000000000, 16)
TEST_INPUT_A = Input("abcde", 60, 8)
TEST_INPUT_B = Input("abcde", 60 + 100000000000000, 8)


def solve() -> None:
    print("Result part a", solve_a(INPUT_A))
    print("Result part b", solve_b(INPUT_B))


def solve_a(input_: Input) -> str:
    string = input_.seed
    n = 0
    while len(string) < input_.word_start + input_.word_length:
        n += 1
        string = string + string[n - 1 : 2 * n - 1][::-1]
    return string[input_.word_start - 1 : input_.word_start - 1 + input_.word_length]


def solve_b(input_: Input) -> str:
    # Reducing twice is enough to make the compute quick
    new_input = Input(input_.seed, reduce(input_), input_.word_length)
    new_start_2 = reduce(new_input)

    n = 0
    string = input_.seed
    while len(string) <= new_start_2 + input_.word_length:
        n += 1
        string = string + string[n - 1 : 2 * n - 1][::-1]

    result = string[new_start_2 - 1 : new_start_2 - 1 + input_.word_length]
    return result


def reduce(input_: Input) -> int:
    # Find how long the string needs to be to have in the piece that will be copied
    n_exact = (1 + math.sqrt(1 + 4 * 2 * input_.word_start)) / 2
    n = math.floor(n_exact)
    string_length_at_n = int(n * (n - 1) / 2 + len(input_.seed))
    string_length_at_n_plus_1 = (n + 1) * (n) / 2 + len(input_.seed)
    if not string_length_at_n <= input_.word_start:
        raise ValueError("String going to be too long")
    password_end = input_.word_start + input_.word_length
    if not string_length_at_n_plus_1 >= password_end:
        raise ValueError("String not going to be long enough")

    # Remember the copy gets flipped
    offset_to_start = input_.word_start - string_length_at_n
    end_of_copy = 2 * n - offset_to_start
    start_of_copy = end_of_copy - input_.word_length
    return start_of_copy


# DIAGRAM:
#     n     2n
#     |     |          start
#     |     |          |  end
#     ..####.         .####..
# abcdefghijk[.......]
#     ^^^^^^^    ->   ^^^^^^^
#          | |        |
#          | |        n(n+1)/2
#          | |
#         -> <- = start - n(n+1/2


if __name__ == "__main__":
    solve()
