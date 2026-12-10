import math
from dataclasses import dataclass

from advent_of_code_2026.helpers import fetch_input

DAY = 6
type Connections = dict[int, list[int]]


@dataclass(frozen=True)
class Coord:
    x: int
    y: int

    def __add__(self, other):
        return Coord(x=self.x + other.x, y=self.y + other.y)

    def __sub__(self, other):
        return Coord(x=self.x - other.x, y=self.y - other.y)


def solve() -> None:
    input_ = fetch_input(DAY)
    print("Result part a", solve_a(input_))
    print("Result part b", solve_b(input_))


def solve_a(input_: list[str]) -> int:
    connections = parse(input_)
    return separate_into_rings(connections)[-1].pop()


def separate_into_rings(connections: Connections) -> list[set[int]]:
    rings = []
    while len(connections) > 1:
        rings.append({k for k, v in connections.items() if len(v) < 4})
        connections = {k: v for k, v in connections.items() if k not in rings[-1]}
        for id_, connected in connections.items():
            connections[id_] = [x for x in connected if x not in rings[-1]]
    rings.append(set(connections.keys()))
    return rings


def find_requested_id_coord(
    location_by_node: dict[int, Coord],
    coord_1: Coord,
    coord_2: Coord,
    coord_3: Coord,
    requested_id: int,
) -> Coord:
    actual_vec_12 = location_by_node[2] - location_by_node[1]
    actual_vec_13 = location_by_node[3] - location_by_node[1]  # noqa: F841 - should be needed but did manually
    requested_vec_12 = coord_2 - coord_1
    requested_vec_13 = coord_3 - coord_1  # noqa: F841 - should be needed but did manually
    if actual_vec_12.x == abs(requested_vec_12.x):
        if actual_vec_12.y == requested_vec_12.y:
            T = [[1, 0], [0, 1]]
        else:
            T = [[-1, 0], [0, -1]]
    else:
        if actual_vec_12.x == requested_vec_12.y:
            T = [[0, 1], [1, 0]]
        else:
            T = [[0, -1], [-1, 0]]

    actual_vec_1request = location_by_node[requested_id] - location_by_node[1]
    transformed_vec_1request = Coord(
        x=actual_vec_1request.x * T[0][0] + actual_vec_1request.y * T[0][1],
        y=actual_vec_1request.x * T[1][0] + actual_vec_1request.y * T[1][1],
    )
    # Hack - deal with the option of reflection manually to save time
    result = coord_1 + transformed_vec_1request
    return result


def solve_b(input_: list[str]) -> Coord:
    connections = parse(input_)
    location_by_node = find_locations(connections)
    if len(connections) == 9:
        # This is the test case
        coord_1, coord_2, coord_3 = Coord(11, 20), Coord(10, 22), Coord(12, 20)
        requested_id = 7
    else:
        coord_1, coord_2, coord_3 = Coord(47, 30), Coord(29, 59), Coord(56, 35)
        requested_id = 2026
    return find_requested_id_coord(
        location_by_node, coord_1, coord_2, coord_3, requested_id
    )


def find_locations(connections: Connections) -> dict[int, Coord]:
    corner = next(
        node for node, connected in connections.items() if len(connected) == 2
    )  # Arbitrary choice which corner

    location_by_node: dict[int, Coord] = {}
    next_node_north: int | None = corner
    y = 0
    while next_node_north is not None:
        x = 0
        location_by_node[next_node_north] = Coord(x, y)
        current: int
        if y == 0:
            current = connections[corner][0]  # Arbitrary choice
        else:
            next_node_east: int | None = None
            for potential_next_node_east in connections[next_node_north]:
                if potential_next_node_east in location_by_node:
                    # Node south
                    continue
                if [
                    n
                    for n in connections[potential_next_node_east]
                    if n in location_by_node and n != next_node_north
                ]:
                    next_node_east = potential_next_node_east
                    break
            if next_node_east is None:
                raise ValueError
            current = next_node_east
        while True:
            x += 1
            location_by_node[current] = Coord(x, y)
            unvisited_neighbours = [
                n for n in connections[current] if n not in location_by_node
            ]
            if x >= math.sqrt(len(connections)) - 1:
                # Reached the end of the line
                break
            current = min(
                unvisited_neighbours,
                key=lambda a: (
                    len([c for c in connections[a] if c not in location_by_node])
                    / len(connections[a])
                ),
            )
        y += 1
        next_node_north = next(
            (n for n in connections[next_node_north] if n not in location_by_node), None
        )
    return location_by_node


def render_grid(
    data: dict[int, Coord],
    connections: Connections,
) -> str:
    if not data:
        return ""

    cols = max(c.x for c in data.values()) + 1
    rows = max(c.y for c in data.values()) + 1

    # Each cell is two text lines: the id, then its connections.
    grid = [[["", ""] for _ in range(cols)] for _ in range(rows)]
    for key, coord in data.items():
        links = ",".join(str(n) for n in connections.get(key, [])) or "-"
        grid[coord.y][coord.x] = [str(key), f"-> {links}"]

    width = max(len(line) for row in grid for cell in row for line in cell)

    sep = "+" + "+".join("-" * (width + 2) for _ in range(cols)) + "+"
    out = [sep]
    for row in grid:
        for i in range(2):
            out.append("|" + "|".join(f" {cell[i]:^{width}} " for cell in row) + "|")
        out.append(sep)
    return "\n".join(out)


def place_items_on_grid(
    data: dict[int, Coord],
    connections: Connections,
) -> None:
    print(render_grid(data, connections))


def parse(input_: list[str]) -> Connections:
    connections: Connections = {}
    for line in input_:
        id_str, ids_str = line.split("-")
        id_ = int(id_str)
        ids = [int(x) for x in ids_str.split(",")]
        connections[id_] = connections.get(id_, []) + ids
        for b in ids:
            connections[b] = connections.get(b, []) + [id_]
    return connections


if __name__ == "__main__":
    solve()
