"""
Solution for day 1 of Advent of Code 2026
"""

def part1(lines: list[str]) -> int:
    """Solution for part 1 of day 1

    Returns:
        int: solution for part 1
    """

    # Count appearances of each number
    count_dict = {}
    for line in lines:
        number = int(line.strip())
        if number in count_dict:
            count_dict[number] += 1
        else:
            count_dict[number] = 1

    # Find top 3 most common numbers
    top_3 = sorted(count_dict.items(), key=lambda x: x[1], reverse=True)[:3]

    # Calculate the product of the 3 numbers multiplied together
    product = 1
    for number, _ in top_3:
        product *= number

    return product

def part2(lines: list[str]) -> int:
    """Solution for part 2 of day 1

    Returns:
        int: solution for part 2
    """

    # Count appearances of each number
    count_dict = {}
    for line in lines:
        number = int(line.strip())
        if number in count_dict:
            count_dict[number] += 1
        else:
            count_dict[number] = 1

    # Find 3 least common numbers
    last_3 = sorted(count_dict.items(), key=lambda x: x[1])[:3]

    return last_3[0][0] * last_3[1][0] * last_3[2][0]
