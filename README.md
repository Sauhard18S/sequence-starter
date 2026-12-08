# Sequence Starter

A small, beginner-friendly Python toolkit for exploring basic DNA sequence analysis.

## Why this project?

Students learning bioinformatics often need a simple place to practise foundational sequence operations without installing a large scientific stack. Sequence Starter provides a few transparent functions that are easy to read, test, and extend.

## Features

- Validate DNA sequences (A, C, G, T)
- Calculate GC content
- Generate the DNA reverse complement
- Transcribe a DNA sequence into RNA
- Run the tools from the command line

## Requirements

- Python 3.9 or newer
- No third-party dependencies

## Quick start

Clone the repository, then run:

```bash
python main.py ATGCGTAC
```

Or use the functions in your own Python code:

```python
from sequence_tools import gc_content, reverse_complement, transcribe

sequence = "ATGCGTAC"
print(gc_content(sequence))
print(reverse_complement(sequence))
print(transcribe(sequence))
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project status

This is an early-stage educational project. It currently focuses on foundational DNA operations and is intended to grow through testing, documentation, and contributions.

## Possible future improvements

- FASTA file input
- Amino-acid translation
- Sequence statistics for multiple sequences
- A simple graphical interface

## Contributing

Bug reports, clear documentation improvements, and beginner-friendly feature suggestions are welcome. Please include tests for new functionality.

## License

MIT. See [LICENSE](LICENSE).
Example Usage

Run the program using:

py main.py ATGCGTAC

Sample Output

Sequence:           ATGCGTAC
Length:              8
GC content:          50.00%
Reverse complement: GTACGCAT
RNA transcript:      AUGCGUAC

Testing

Run the unit tests using:

py -m unittest discover -s tests -v

The project currently includes five unit tests covering DNA validation, GC content, reverse complement, transcription, and input normalization.

All five tests have passed in local testing.

Future Improvements

- FASTA file support
- Protein sequence translation
- Multiple sequence analysis
- Additional DNA statistics

Learning Objectives

This project introduces Python programming, DNA sequence analysis, computational biology, and basic bioinformatics concepts.

An educational open-source project for beginners in bioinformatics.
