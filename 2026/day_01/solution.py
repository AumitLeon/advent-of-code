from pathlib import Path
from collections import Counter


def parse_input() -> list[int]:
    inputs = []
    with open(Path(__file__).parent / "input.txt") as file:
        for line in file:
            inputs.append(int(line))

    return inputs


def solution_part_1(inputs: list[int]) -> int:
    counter = Counter(inputs)
    res = 1
    for num_cnt in counter.most_common()[:3]:
        res *= num_cnt[0]
    return res


def solution_part_2(inputs: list[int]) -> int:
    counter = Counter(inputs)
    res = 1
    for num_cnt in counter.most_common()[::-1][:3]:
        res *= num_cnt[0]
    return res


if __name__ == "__main__":
    inputs = parse_input()
    print(f"Solution part 1: {solution_part_1(inputs)}")
    print(f"Solution part 2: {solution_part_2(inputs)}")
