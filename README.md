# FASTA Stats

Reads a DNA/RNA FASTA file and reports the length, GC content and base composition of each sequence.

## How to run
Needs Python 3.6 or newer. No extra libraries.

    python fasta_stats.py human_mito.fasta > output.txt

Replace `human_mito.fasta` with any DNA/RNA FASTA file.

In IDLE: open fasta_stats.py, press Shift+F5 and type human_mito.fasta

## Dataset
Human mitochondrial genome, NCBI accession NC_012920.1:
https://www.ncbi.nlm.nih.gov/nuccore/NC_012920.1

## Decisions
- Lowercase letters are treated the same as uppercase.
- GC content counts only A, C, G, T and U, so unknown bases (N) do not affect it.
- Composition lists every letter found, including N.
- Protein FASTA files are not supported.
