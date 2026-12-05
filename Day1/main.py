#!/usr/bin/env python
import argparse
from collections import Counter
from math import prod


def main(input_file):
    """
    each line is a number, use a counter to count occurrences of each number.
    """
    with open(input_file, "r") as f:
        numbers = [int(line.strip()) for line in f.readlines()]
    counters = Counter(numbers)
    sorted_list = sorted(list(counters.keys()), key=lambda x: counters[x], reverse=True)
    three_most_common = sorted_list[:3]
    three_least_common = sorted_list[-3:]
    print("Part 1:", prod(three_most_common))
    print("Part 2:", prod(three_least_common))


def parse_args():
    parser = argparse.ArgumentParser(description="Test or full input")
    parser.add_argument("--test", action="store_true", help="Use test input")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    if args.test:
        input_file = "input_test.txt"
    else:
        input_file = "input.txt"
    main(input_file)
