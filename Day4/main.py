from collections import Counter
import argparse

def main(input_file):
    with open(input_file, "r") as f:
        lines = f.read().splitlines()
    barcodes = barcode_parser(lines)
    p1 = 0
    for b in barcodes:
        if set(b) == {"?"}:
            p1 += 1
            continue 
        p1 += find_pattern(b)
    print(p1)

    p2 = find_pattern(concat_barcodes(barcodes))
    print(p2)

def concat_barcodes(barcodes):
    """
    Concatenate barcodes into a single string.
    """
    return "".join(["".join(barcode) for barcode in barcodes])


def find_pattern(barcode):
    for k in range(1,len(barcode)+1):
        #Check that every letter repeating each k is the same. 1, 1+k, etc... and 2, 2+k, etc... and so on.
        #Smallest k that satisfies this is the answer.
        is_pattern = True
        for i in range(k):
            letter = barcode[i]
            if letter == "?":
                is_wildcard = True
            else:
                is_wildcard = False
            for j in range(i, len(barcode), k):
                if barcode[j] != letter and barcode[j] != "?" and is_wildcard == False:
                    is_pattern = False
                    break
                elif is_wildcard and barcode[j] != "?":
                    letter = barcode[j]
                    is_wildcard = False
            if not is_pattern:
                break
        if is_pattern:
            pattern_length = k
            break
    return pattern_length



def barcode_parser(lines):
    """
    Filter out all barcodes made of only ?. This reduces cost.
    """
    barcodes = []
    for line in lines:
        barcode = line.split(" ")[0]
        #Split each letter and then make a set.
        barcode = [letter for letter in barcode]    
        barcodes.append(barcode)
    return barcodes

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