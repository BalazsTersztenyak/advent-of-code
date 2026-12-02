"""Day 2 implementation for Advent of Code 2026.
"""

def part1(lines: list[str]) -> int:
    """Solution for part 1 of day 2

    Returns:
        int: solution for part 1
    """

    positions = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    program = lines[0].strip()

    total_dist = 0
    pos = 0
    for color in program:
        new_pos = positions[color]
        dist = (new_pos - pos) % 6
        if dist == 0:
            dist = 6
        total_dist += dist
        pos = new_pos

    return total_dist

def part2(lines: list[str]) -> int:
    """Solution for part 2 of day 2

    Returns:
        int: solution for part 2
    """

    program = lines[0].strip()

    def create_new_program(program: str) -> str:
        positions = {'r': 0, 'o': 5, 'y': 4, 'g': 3, 'b': 2, 'v': 1}
        new_program = sorted(program, key=positions.__getitem__)
        return ''.join(new_program)

    new_program = create_new_program(program)
    # print(f"New program: {new_program}")
    return part1([new_program])
