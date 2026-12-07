#!/usr/bin/env python
import argparse
import re
from collections import deque
from itertools import product


def main(input_file):
    with open(input_file, "r") as f:
        line = f.read().strip().split(" ")
    combos = (c for length in range(1, 4) for c in product(line, repeat=length))
    results = set()
    for c in combos:
        result = interpretor(instructions=c)
        if result not in results:
            results.add(result)

    print("P1: ", sum(results))

    p2 = explore(instructions=tuple(line))
    print("P2: ", sum(p2))


def interpretor(number=0, instructions=[]):
    for char in instructions:
        if re.match(r"^\[\d+\]$", char):
            # Append
            number = number * 10 + int(char[1])
        elif re.match(r"^\[\*\d+\]$", char):
            # Multiply
            number = number * int(char[2])
        elif re.match(r"^\[/\d+\]$", char):
            # Divide
            number = number // int(char[2])
        elif re.match(r"^\[\d+->\d+\]$", char):
            # Replace
            strs = str(number)
            for i, n in enumerate(strs):
                if n == char[1]:
                    strs = strs[:i] + char[-2] + strs[i + 1 :]
            number = int(strs)
        elif re.match(r"^\[oct\]$", char):
            # Octal
            number = int(oct(number)[2:])
        elif re.match(r"^\[bksp\]$", char):
            # Backspace
            number = number // 10
    return number


def explore(instructions):
    reachable = {0}
    queue = deque([0])

    while queue:
        number = queue.popleft()

        for button in instructions:
            new_number = interpretor(number, [button])

            # The microwave ignores operations exceeding 9999
            if new_number > 9999:
                continue

            if new_number not in reachable:
                reachable.add(new_number)
                queue.append(new_number)

    return reachable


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
