from os import wait
from pathlib import Path
import math
from functools import lru_cache


def parse_input(input_small=False) -> tuple[list[tuple[int, int, int]], int]:
    coordinates = []
    input_file = "input.txt" if not input_small else "small_input.txt"
    n = 10 if input_small else 1000
    with open(Path(__file__).parent / input_file) as file:
        for line in file:
            coordinates.append(tuple([int(val) for val in line.split(",")]))

    return coordinates, n


@lru_cache
def compute_distance(coord1: tuple[int, int, int], coord2: tuple[int, int, int]):
    return math.dist(coord1, coord2)


def create_key(coord1: tuple[int, int, int], coord2: tuple[int, int, int]) -> tuple:
    return tuple(sorted(coord1 + coord2))


def compute_sorted_distances(
    coordinates: list[tuple[int, int, int]],
) -> list[tuple[tuple[int, int, int], tuple[int, int, int], float]]:
    distances = []
    seen = {}
    for i in range(len(coordinates)):
        for j in range(i + 1, len(coordinates)):

            key = create_key(coordinates[i], coordinates[j])
            if key not in seen:
                distances.append(
                    (
                        coordinates[i],
                        coordinates[j],
                        compute_distance(coordinates[i], coordinates[j]),
                    )
                )

    return sorted(distances, key=lambda x: x[2])


def solution_part1(coordinates: list[tuple[int, int, int]], n: int) -> int:
    sorted_distances = compute_sorted_distances(coordinates)
    incrementing_key = -1
    connection_map = {}
    connections = {}

    for i in range(n):
        coord1, coord2, _ = sorted_distances[i]
        if coord1 not in connection_map and coord2 not in connection_map:
            # New circuit
            incrementing_key += 1
            connection_map[coord1] = incrementing_key
            connection_map[coord2] = incrementing_key
            if incrementing_key not in connections:
                connections[incrementing_key] = set([coord1, coord2])
            else:
                connections[incrementing_key].add(coord1)
                connections[incrementing_key].add(coord2)
        else:

            if (
                coord1 in connection_map
                and coord2 in connection_map
                and connection_map[coord1] == connection_map[coord2]
            ):
                continue

            if coord1 in connection_map and coord2 not in connection_map:
                connections[connection_map[coord1]].add(coord2)
                connection_map[coord2] = connection_map[coord1]
            elif coord2 in connection_map and coord1 not in connection_map:
                connections[connection_map[coord2]].add(coord1)
                connection_map[coord1] = connection_map[coord2]
            else:
                # Unioning 2 different junctions
                incrementing_key += 1
                connections[incrementing_key] = connections[
                    connection_map[coord1]
                ].union(connections[connection_map[coord2]])

                previous_junctions = set(
                    connections.pop(connection_map[coord1]).union(
                        connections.pop(connection_map[coord2])
                    )
                )

                for junction in previous_junctions:
                    connection_map[junction] = incrementing_key

    circuit_sizes = []
    for junction_boxes in connections.values():
        circuit_sizes.append(len(junction_boxes))

    sorted_sizes = sorted(circuit_sizes, reverse=True)
    return math.prod(sorted_sizes[:3])


def solution_part2(coordinates: list[tuple[int, int, int]]) -> int:
    sorted_distances = compute_sorted_distances(coordinates)
    incrementing_key = -1
    connection_map = {}
    connections = {}
    num_junction_boxes = len(coordinates)

    for i in range(len(sorted_distances)):
        coord1, coord2, _ = sorted_distances[i]
        if coord1 not in connection_map and coord2 not in connection_map:
            # New junction thread
            incrementing_key += 1
            connection_map[coord1] = incrementing_key
            connection_map[coord2] = incrementing_key
            if incrementing_key not in connections:
                connections[incrementing_key] = set([coord1, coord2])
            else:
                connections[incrementing_key].add(coord1)
                connections[incrementing_key].add(coord2)
            if len(connections[incrementing_key]) == num_junction_boxes:
                return coord1[0] * coord2[0]
        else:
            if (
                coord1 in connection_map
                and coord2 in connection_map
                and connection_map[coord1] == connection_map[coord2]
            ):
                continue

            if coord1 in connection_map and coord2 not in connection_map:
                connections[connection_map[coord1]].add(coord2)
                connection_map[coord2] = connection_map[coord1]
                if len(connections[connection_map[coord1]]) == num_junction_boxes:
                    return coord1[0] * coord2[0]

            elif coord2 in connection_map and coord1 not in connection_map:
                connections[connection_map[coord2]].add(coord1)
                connection_map[coord1] = connection_map[coord2]
                if len(connections[connection_map[coord2]]) == num_junction_boxes:
                    return coord1[0] * coord2[0]

            else:
                # Unioning 2 different junctions
                incrementing_key += 1
                connections[incrementing_key] = connections[
                    connection_map[coord1]
                ].union(connections[connection_map[coord2]])

                previous_junctions = set(
                    connections.pop(connection_map[coord1]).union(
                        connections.pop(connection_map[coord2])
                    )
                )

                for junction in previous_junctions:
                    connection_map[junction] = incrementing_key

                if len(connections[incrementing_key]) == num_junction_boxes:
                    return coord1[0] * coord2[0]

        if len(connections[incrementing_key]) == num_junction_boxes:
            return coord1[0] * coord2[0]


if __name__ == "__main__":
    coordinates, n = parse_input()
    print(f"Solution part 1: {solution_part1(coordinates, n)}")
    print(f"Solution part 2: {solution_part2(coordinates)}")
