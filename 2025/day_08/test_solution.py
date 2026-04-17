from .solution import parse_input, solution_part1, solution_part2


def test_parse_input():
    coordinates, n = parse_input()
    assert len(coordinates) == 1000
    assert n == 1000


def test_solution_part1():
    coordinates, n = parse_input()
    result = solution_part1(coordinates, n)
    assert result == 131580


def test_solution_part2():
    coordinates, n = parse_input()
    result = solution_part2(coordinates)
    assert result == 6844224
