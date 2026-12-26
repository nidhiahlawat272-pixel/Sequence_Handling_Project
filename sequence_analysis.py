
from collections import Counter
import argparse

def read_fasta(filename):

    sequences = {}
    name = None

    with open(filename, "r") as file:

        for line in file:

            line = line.strip()

            if not line:
                continuecontinuecontinue

            if line.startswith(">"):

                name = line[1:]
                sequences[name] = ""

            elif name is not None:

                sequences[name] += line.upper()

            else:
                raise ValueError("Invalid FASTA format")

    return sequences


def analyze_sequence(name, sequence):

    length = len(sequence)

    composition = Counter(sequence)

    a = composition.get("A", 0)
    t = composition.get("T", 0)
    g = composition.get("G", 0)
    c = composition.get("C", 0)

    gc_content = ((g + c) / length * 100) if length else 0

    print("\nSequence:", name)
    print("Length:", length)
    print("A:", a)
    print("T:", t)
    print("G:", g)
    print("C:", c)

    print("GC Content:", round(gc_content, 2), "%")

    print("Composition:", dict(composition))


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("fasta_file")

    args = parser.parse_args()

    sequences = read_fasta(args.fasta_file)

    for name, sequence in sequences.items():

        analyze_sequence(name, sequence)


if __name__ == "__main__":

    main()
