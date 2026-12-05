#!/usr/bin/env python
import argparse
from functools import lru_cache


def main(input_file):
    with open(input_file, "r") as f:
        lines = f.read().splitlines()
    coords = set(puzzle_parser(lines))
    count = 0
    p2 = 0
    for idx in coords:
        if idx[0] == len(lines) - 1 or idx[1] == len(lines[0]) - 1:
            continue
        neighbours_line = find_neighbours_line(idx[0], tuple(coords))
        neighbours_column = find_neighbours_column(idx[1], tuple(coords))
        # We check for distance between neighbours and check in neighbours column if they exist
        for n_l in neighbours_line:
            if n_l[1] == idx[1] or n_l[1] < idx[1]:
                continue
            lateral_dist = n_l[1] - idx[1]
            if (idx[0] + lateral_dist, idx[1]) in neighbours_column and (
                idx[0] + lateral_dist,
                idx[1] + lateral_dist,
            ) in coords:
                count += 1

    print(f"Part1 : {count}")

    # Part 2 is the same, but squares can be rotated. So we need to check backward and try to find vectors.
    find_neighbours_line.cache_clear()
    find_neighbours_column.cache_clear()
    for idx in coords:
        if idx[0] == 0 or idx[1] == 0:
            continue
        preceding_squares = find_preceding_squares(idx, coords)
        for p in preceding_squares:
            dx = idx[0] - p[0]
            dy = idx[1] - p[1]
            # At this point, two squares are possible from this edge, one above, one under
            # If under,  idx_y += dx and idx_x -= dy and p_x += dy and p_y -= dx
            # Else, idx_y -= dx and idx_x += dy and p_x -= dy and p_y += dx

            if (idx[0] + dy, idx[1] - dx) in coords and (
                p[0] + dy,
                p[1] - dx,
            ) in coords:
                p2 += 1
    print(f"Part2 : {count + p2}")


def find_preceding_squares(coords_square, coords):
    preceding_squares = []
    for p in coords:
        if p[0] < coords_square[0] and p[1] < coords_square[1]:
            preceding_squares.append(p)
    return preceding_squares


@lru_cache(maxsize=None)
def find_neighbours_line(line, coords):
    neighbours_l = []
    for idx in coords:
        if idx[0] == line:
            neighbours_l.append(idx)
    return neighbours_l


@lru_cache(maxsize=None)
def find_neighbours_column(col, coords):
    neighbours_c = []
    for idx in coords:
        if idx[1] == col:
            neighbours_c.append(idx)
    return neighbours_c


def puzzle_parser(lines):
    """
    Input is a list of # and . chars. # corresponds to a square corner. We need to parse coordinates of all the #.
    """
    coords = []
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] == "#":
                coords.append((i, j))
    return coords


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
