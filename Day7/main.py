#!/usr/bin/env python
import argparse
import re
from fractions import Fraction as F


def main(input_file, test=False):
    with open(input_file, "r") as f:
        lines = f.read().splitlines()

    equations = parse_lines(lines)
    rows, pivot_row = gauss_pivot(equations)

    print("SHOVEL is at: ", get_coords("SHOVEL", rows, pivot_row))
    print("X is at: ", get_coords("X", rows, pivot_row))


def gauss_pivot(equations):
    # Columns = every id that appears in at least one equation
    columns = sorted({id for coeffs, _ in equations for id in coeffs})
    h = 0  # next pivot row
    pivot_row = {}  # column id -> row index of its pivot

    for k in columns:
        # Find a row >= h that contains column k (any nonzero works with Fractions)
        i_pivot = next(
            (i for i in range(h, len(equations)) if k in equations[i][0]), None
        )
        if i_pivot is None:
            continue  # no pivot: k is a free variable

        # Swap the pivot row into position h
        equations[h], equations[i_pivot] = equations[i_pivot], equations[h]

        # Normalize: the pivot becomes 1
        coeffs, rhs = equations[h]
        p = coeffs[k]
        coeffs = {id: c / p for id, c in coeffs.items()}
        rhs = [rhs[0] / p, rhs[1] / p]
        equations[h] = (coeffs, rhs)

        # Clear column k in ALL other rows (above and below)
        for i in range(len(equations)):
            if i != h and k in equations[i][0]:
                other_coeffs, other_rhs = equations[i]
                f = other_coeffs[k]
                for id, c in coeffs.items():
                    other_coeffs[id] = other_coeffs.get(id, F(0)) - f * c
                    if other_coeffs[id] == 0:
                        del other_coeffs[id]
                other_rhs[0] -= f * rhs[0]
                other_rhs[1] -= f * rhs[1]

        pivot_row[k] = h
        h += 1

    # Rows h.. have no coefficients left: they must read 0 = 0
    for i in range(h, len(equations)):
        if equations[i][1] != [0, 0]:
            raise ValueError("contradictory equations")

    return equations, pivot_row


def get_coords(id, equations, pivot_row):
    if id not in pivot_row:
        return None  # free variable
    coeffs, rhs = equations[pivot_row[id]]
    if len(coeffs) > 1:
        return None  # still depends on free variables
    if rhs[0].denominator != 1 or rhs[1].denominator != 1:
        return (float(rhs[0]), float(rhs[1]))
    return (int(rhs[0]), int(rhs[1]))


def parse_lines(lines):
    equations = []
    for line in lines:
        line = line.strip()
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            equations.append(({m[1]: F(1)}, [F(int(m[2])), F(int(m[3]))]))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            row = {}
            for name, k in ((m[1], 1), (m[4], -1)):
                row[name] = row.get(name, F(0)) + k
            row = {n: c for n, c in row.items() if c != 0}
            equations.append((row, [F(int(m[2])), F(int(m[3]))]))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            row = {}
            for name, k in ((m[1], 2), (m[2], -1), (m[3], -1)):
                row[name] = row.get(name, F(0)) + k
            row = {n: c for n, c in row.items() if c != 0}
            equations.append((row, [F(0), F(0)]))
    return equations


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
    main(input_file, test=args.test)
