"""Day 3 implementation for Advent of Code 2026.
"""

def part1(lines: list[str]) -> int:
    """Solution for part 1 of day 3

    Returns:
        int: solution for part 1
    """

    matrix = [[1 if char == '#' else 0 for char in line.strip()] for line in lines]
    # print(f"Matrix: {matrix}")
    # print(f"Matrix length: {len(matrix)}")
    # print(f"Matrix width: {len(matrix[0])}")

    number_of_squares = 0
    for i  in range(1, len(matrix)):
        corners = [(0, 0), (0, i), (i, 0), (i, i)]
        for _ in range(len(matrix) - i):
            for _ in range(len(matrix[0]) - i):
                # print(f"Checking corners: {corners}")
                if all(matrix[y][x] == 1 for x, y in corners):
                    number_of_squares += 1
                    # print(f"Found square with corners: {corners}")
                corners = [(x + 1, y) for x, y in corners]
            corners = [(x - len(matrix[0])+i, y + 1) for x, y in corners]

    return number_of_squares

def part2(lines: list[str]) -> int:
    """Solution for part 2 of day 3

    Returns:
        int: solution for part 2
    """
    matrix = [[1 if char == '#' else 0 for char in line.strip()] for line in lines]

    number_of_squares = 0
    for i  in range(1, len(matrix)):
        shapes = set()
        corners = [(0, 0), (0, i), (i, 0), (i, i)]
        while tuple(sorted(corners)) not in shapes:
            key = tuple(sorted(corners))
            shapes.add(key)
            # print(f"Added shape: {key}")
            for _ in range(len(matrix) - i):
                for _ in range(len(matrix[0]) - i):
                    # print(f"Checking corners: {corners}")
                    if all(matrix[y][x] == 1 for x, y in corners):
                        number_of_squares += 1
                        # print(f"Found square with corners: {corners}")
                    corners = [(x + 1, y) for x, y in corners]
                corners = [(x - len(matrix[0])+i, y + 1) for x, y in corners]

            # shift back to the top left corner
            # print(f"Shifting back to top left corner: {corners}")
            corners = [(x, y - len(matrix)+i) for x, y in corners]
            # print(f"Rotating square one step counter clockwise: {corners}")

            # rotate square one step counter clockwise
            corners = [(corners[0][0] + 1, corners[0][1]),
                       (corners[1][0], corners[1][1] - 1),
                       (corners[2][0], corners[2][1] + 1),
                       (corners[3][0] - 1, corners[3][1])]
            # print(f"Rotated square: {corners}")

    return number_of_squares
