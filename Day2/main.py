from collections import Counter
import argparse

def main(input_file):
    """
    each line is a number, use a counter to count occurrences of each number.
    """
    with open(input_file, "r") as f:
        program = f.readline().strip()
        sequence = "oygbvr"
    p1 = move_recursively(program, sequence)
    print(f"Answer part 1: {p1}")
    p2 = move_recursively(rearrange_program(program, sequence), sequence)
    print(f"Answer part 2: {p2}")
    
def move_recursively(program, sequence, count=0):
    if len(program) == 0:
        return count
    next_checkpoint = program[0]
    print(next_checkpoint)
    
    index_in_sequence = sequence.index(next_checkpoint)
    print(f"index_in_sequence: {index_in_sequence}")
    new_sequence = sequence[index_in_sequence+1:] + sequence[:index_in_sequence+1]
    count += index_in_sequence + 1
    print(f"Robot moved {index_in_sequence + 1} steps to reach {next_checkpoint}")
    print(f"new_sequence: {new_sequence}")
    count = move_recursively(program[1:], new_sequence, count)
    return count

def rearrange_program(program, sequence):
    """
    Rearrange program to move furthest in sequence
    """
    counter = Counter(program)
    distance_by_letter = {letter: sequence.index(letter)+1 for letter in counter.keys()}
    new_sequence = ''.join(letter * counter[letter] for letter in sorted(counter.keys(), key=lambda x: distance_by_letter[x], reverse=True))
    print(new_sequence)
    return new_sequence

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