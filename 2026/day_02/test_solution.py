from .solution import parse_input, construct_dist_map, solution_part_1, solution_part_2


def test_parse_input():
    inputs = parse_input()
    assert len(inputs) == 1070


def test_construct_map():
    assert len(construct_dist_map()) == 36


def test_solution_part_1():
    inputs = parse_input()
    dist_map = construct_dist_map()
    assert solution_part_1(inputs, dist_map) == 3856


def test_solution_t_2():
    inputs = parse_input()
    dist_map = construct_dist_map()
    assert solution_part_2(inputs, dist_map) == 6415
