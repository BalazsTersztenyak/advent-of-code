"""Main entry point for Advent of Code 2026 solutions.
"""

import argparse
import time
import importlib

from utils import read_lines_from_file


def main(args):
    """Main function to run the solution for a specific day.

    Args:
        args (argparse.Namespace): Parsed command-line arguments
    """

    lines = read_lines_from_file(f"day{args.day}/{args.filename}")

    try:
        day = importlib.import_module(f"day{args.day}.day{args.day}")
        start = time.time()
        print(f"Day {args.day}, Part 1: {day.part1(lines)}")
        mid = time.time()
        print(f"Execution time: {mid - start} seconds")
        print(f"Day {args.day}, Part 2: {day.part2(lines)}")
        end = time.time()
        print(f"Execution time: {end - mid} seconds")
    except ImportError:
        print(f"No solution implemented for day {args.day}.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Advent of Code 2026 Solutions")
    parser.add_argument("day", type=int, help="Day of the challenge to run")
    parser.add_argument("filename", help="Name of the input file")
    args = parser.parse_args()
    main(args)
