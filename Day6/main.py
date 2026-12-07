#!/usr/bin/env python
import argparse
import networkx as nx
import numpy as np


def main(input_file, test=False):
    light_grid = nx.Graph()
    with open(input_file, "r") as f:
        lights = [line.strip().split("-") for line in f.readlines()]
        for light in lights:
            first_light = light[0]
            others = light[1].split(",")
            for other in others:
                light_grid.add_edge(first_light, other)

    # Find center of the graph
    center = nx.center(light_grid)
    print(f"Center of the graph: {center}")

    # Part 2: ref coordinates
    if test:
        ref = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
        id_tgt = "7"
    else:
        ref = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
        id_tgt = "2026"
    r_i_coords = []
    for i in ref:
        # Distance between point and 2026
        r_i = nx.shortest_path_length(light_grid, source=str(i), target=id_tgt)
        r_i_coords.append((r_i, ref[i]))

    print(f"Coordinates of the lights relative to {id_tgt}: {r_i_coords}")
    possible_coords = triangulate(r_i_coords)
    known_coords = dict(ref)

    while len(possible_coords) > 1:
        print("Underconstrained, picking another point.")

        # Pick a random node that isn't already positioned
        candidates = [
            n for n in light_grid.nodes
            if n not in known_coords
        ]

        new_point = str(np.random.choice(candidates))

        # Find its coordinates using the existing references
        distances = [
            (
                nx.shortest_path_length(
                    light_grid,
                    source=str(i),
                    target=new_point
                ),
                ref[i]
            )
            for i in ref
        ]

        new_coords = triangulate(distances)

        if len(new_coords) != 1:
            continue

        new_coords = new_coords[0]

        # We now know the coordinates of this new light!
        known_coords[new_point] = new_coords

        # Add it as a new reference for the target
        r = nx.shortest_path_length(
            light_grid,
            source=new_point,
            target=id_tgt
        )

        r_i_coords.append((r, new_coords))

        possible_coords = triangulate(r_i_coords)

    print(f"Possible coordinates of {id_tgt}: {possible_coords}")


def triangulate(r_i_coords, max_coords=(1000, 1000)):
    # System to solve is |x_ref - x_i| + |y_ref - y_i| = r_i for each reference point
    possible_coords = []
    for i in range(max_coords[0]):
        for j in range(max_coords[1]):
            valid = True
            for r_i, (x_ref, y_ref) in r_i_coords:
                if abs(x_ref - i) + abs(y_ref - j) != r_i:
                    valid = False
                    break
            if valid:
                possible_coords.append((i, j))
    return possible_coords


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
