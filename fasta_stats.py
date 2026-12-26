import sys


def read_fasta(path):
    """Return a list of (name, sequence) pairs from a FASTA file."""
    records = []
    name = None
    parts = []
    with open(path) as file:
        for line in file:
            line = line.strip()
            if line.startswith(">"):          # a new sequence starts
                if name is not None:
                    records.append((name, "".join(parts)))
                name = line[1:]
                parts = []
            elif line and name is not None:   # a line of sequence
                parts.append(line.upper())
    if name is not None:                      # save the last one
        records.append((name, "".join(parts)))
    return records


def report(name, seq):
    """Print length, GC content and composition of one DNA/RNA sequence."""
    length = len(seq)
    print("Sequence:", name)
    print("Length:", length)

    # GC% uses only clear bases, so unknown letters like N don't distort it
    gc = seq.count("G") + seq.count("C")
    clear = gc + seq.count("A") + seq.count("T") + seq.count("U")
    if clear > 0:
        print(f"GC content: {100 * gc / clear:.2f}%")
    else:
        print("GC content: not available")

    print("Composition:")
    for base in sorted(set(seq)):
        count = seq.count(base)
        print(f"  {base}: {count} ({100 * count / length:.2f}%)")
    print()


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python fasta_stats.py <file.fasta>")
    records = read_fasta(sys.argv[1])
    if not records:
        sys.exit("No FASTA sequences found in this file.")
    for name, seq in records:
        report(name, seq)


if __name__ == "__main__":
    main()
