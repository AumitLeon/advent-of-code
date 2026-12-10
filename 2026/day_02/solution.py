from pathlib import Path
from collections import Counter

WAYPOINTS = ["r", "o", "y", "g", "b", "v"]
N = len(WAYPOINTS)


def compute_dist(char1: str, char2: str):
    char1_idx = WAYPOINTS.index(char1)
    char2_idx = WAYPOINTS.index(char2)

    if char1_idx == char2_idx:
        return N
    elif char1_idx < char2_idx:
        return char2_idx - char1_idx
    else:
        return char2_idx + (N - char1_idx)


def construct_key(char1, char2):
    return f"{char1}-{char2}"


def construct_dist_map() -> dict[str, int]:
    dist_map = {}
    for color in WAYPOINTS:
        for second_color in WAYPOINTS:
            dist_map[construct_key(color, second_color)] = compute_dist(
                color, second_color
            )
    return dist_map


def parse_input() -> list[int]:
    inputs = []
    with open(Path(__file__).parent / "input.txt") as file:
        for line in file:
            inputs.extend(list(line.rstrip()))
    return inputs


def solution_part_1(inputs, map) -> int:

    curr_char = "r"
    dist = 0
    for char in inputs:
        next_char = char
        dist += map[construct_key(curr_char, next_char)]
        curr_char = next_char

    return dist


def solution_part_2(inputs, map) -> int:
    counts = Counter(inputs)
    curr_key = "r"
    dist = 0
    while counts:
        dist += counts[curr_key] * N
        counts.pop(curr_key)
        if counts:
            existing_keys = list(counts.keys())
            dist_selection = []
            for key in existing_keys:
                score = map[construct_key(curr_key, key)]
                dist_selection.append((key, score))

            sorted_dist_selection = sorted(
                dist_selection, key=lambda x: x[1], reverse=True
            )
            curr_key = sorted_dist_selection[0][0]
            dist += sorted_dist_selection[0][1]
            counts[sorted_dist_selection[0][0]] -= 1
    return dist


if __name__ == "__main__":
    inputs = parse_input()
    dist_map = construct_dist_map()
    print(f"Solution part 1: {solution_part_1(inputs, dist_map)}")
    print(f"Solution part 2: {solution_part_2(inputs, dist_map)}")
