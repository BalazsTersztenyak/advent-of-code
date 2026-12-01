import numpy as np


def main():
    lines = read_lines("input6.txt")
    matrix = create_problem_matrix(lines)
    results = calc_all_problems(matrix)
    print(results)

def read_lines(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
        lines = [line.strip() for line in lines]
        return lines

def create_problem_matrix(lines):
    matrix = np.array([line.split() for line in lines])
    return matrix

def calc_problem(col, sum=True):
    if sum:
        total = 0
    else:
        total = 1

    for i in range(len(col)):
        if sum:
            total += int(col[i])
        else:
            total *= int(col[i])
    return total

def calc_all_problems(matrix):
    results = []
    for i in range(matrix.shape[1]):
        col = matrix[:, i]
        result = calc_problem(col[:-1], sum=(col[-1] == '+'))
        results.append(result)

    result = sum(results)
    return result

if __name__ == "__main__":
    main()