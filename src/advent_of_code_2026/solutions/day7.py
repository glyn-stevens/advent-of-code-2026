from __future__ import annotations

import re
from dataclasses import dataclass

import numpy as np

from advent_of_code_2026.helpers import fetch_input

DAY = 7


@dataclass(frozen=True)
class Coord:
    x: int
    y: int

    def __add__(self, other: Coord) -> Coord:
        return Coord(x=self.x + other.x, y=self.y + other.y)

    def __sub__(self, other: Coord) -> Coord:
        return Coord(x=self.x - other.x, y=self.y - other.y)

    def __truediv__(self, other: int) -> Coord:
        return Coord(x=int(self.x / other), y=int(self.y / other))

    def __neg__(self) -> Coord:
        return Coord(x=-self.x, y=-self.y)

    def to_complex(self) -> complex:
        return self.x + self.y * 1j

    @classmethod
    def from_complex(cls, com: complex) -> Coord:
        return Coord(int(com.real), int(com.imag))


@dataclass(frozen=True)
class At(Coord):
    id_: str

    @property
    def nodes(self) -> set[str]:
        return {self.id_}


@dataclass(frozen=True)
class Between:
    a: str
    b: str
    middle: str

    @property
    def nodes(self) -> set[str]:
        return {self.a, self.b, self.middle}


@dataclass(frozen=True)
class Relative:
    from_: str
    to: str
    vector: Coord

    @property
    def nodes(self) -> set[str]:
        return {self.to, self.from_}


Rule = At | Between | Relative


def solve() -> None:
    input_ = fetch_input(DAY)
    print("Result part a", solve_a(input_))
    print("Result part b", solve_b(input_))


def solve_a(input_: list[str]) -> Coord:
    all_nodes = {node[0]: node[1] for line in input_ if (node := parse(line))}
    return find_position_of("SHOVEL", all_nodes)


def find_position_of(to_find: str, all_nodes: dict[str, Rule]) -> Coord:
    node_position = all_nodes[to_find]
    match node_position:
        case Coord():
            return node_position
        case Between():
            a_pos = find_position_of(node_position.a, all_nodes)
            b_pos = find_position_of(node_position.b, all_nodes)
            return (a_pos + b_pos) / 2
        case Relative():
            return find_position_of(node_position.to, all_nodes) + node_position.vector


def solve_b(input_: list[str]) -> Coord:
    rules = [parse(line)[1] for line in input_]
    all_nodes = list({node_id for rule in rules for node_id in rule.nodes})
    equations_coeff_matrix = []
    equations_dependent_vars = []
    for rule in rules:
        coeffs_row = [0] * (len(all_nodes))
        match rule:
            case At():
                coeffs_row[all_nodes.index(rule.id_)] = 1
                dependent = rule.to_complex()
            case Between():
                # middle = a + b /2   ->   a + b - 2*middle = 0
                coeffs_row[all_nodes.index(rule.a)] = 1
                coeffs_row[all_nodes.index(rule.b)] = 1
                coeffs_row[all_nodes.index(rule.middle)] = -2
                dependent = 0
            case Relative():
                # to = from + vector   ->   to - from - vector = 0
                coeffs_row[all_nodes.index(rule.to)] = 1
                coeffs_row[all_nodes.index(rule.from_)] = -1
                dependent = (-rule.vector).to_complex()
            case _:
                raise ValueError("Unexpected type of instruction")
        equations_dependent_vars.append(dependent)
        equations_coeff_matrix.append(coeffs_row)
    result = np.linalg.lstsq(
        np.array(equations_coeff_matrix), np.array(equations_dependent_vars), rcond=None
    )
    x_coord = result[0][all_nodes.index("X")]
    return Coord.from_complex(x_coord)


def nodes(position: Rule) -> set[str]:
    match position:
        case Coord():
            return {position.id_}
        case Between():
            return {position.a, position.b, position.middle}
        case Relative():
            return {position.from_, position.to}


def parse(line: str) -> tuple[str, Rule]:
    if match := re.match(r"(\w+) is at (\d+),(\d+)", line):
        return match[1], At(x=int(match[2]), y=int(match[3]), id_=match[1])
    if match := re.match(r"(\w+) is (-?\+?\d+),(-?\+?\d+) from (\w+)", line):
        return match[1], Relative(
            vector=Coord(int(match[2]), int(match[3])), to=match[4], from_=match[1]
        )
    if match := re.match(r"(\w+) is between (\w+) and (\w+)", line):
        return match[1], Between(a=match[2], b=match[3], middle=match[1])
    raise ValueError(f"Couldn't parse {line=}")


if __name__ == "__main__":
    solve()
