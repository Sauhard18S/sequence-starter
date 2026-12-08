"""Command-line interface for Sequence Starter."""
import argparse
from sequence_tools import gc_content, reverse_complement, transcribe, validate_dna


def main():
    parser = argparse.ArgumentParser(description="Explore basic DNA sequence properties.")
    parser.add_argument("sequence", help="DNA sequence using A, C, G and T")
    args = parser.parse_args()

    try:
        dna = validate_dna(args.sequence)
    except (TypeError, ValueError) as error:
        parser.error(str(error))

    print(f"Sequence:           {dna}")
    print(f"Length:             {len(dna)}")
    print(f"GC content:         {gc_content(dna):.2f}%")
    print(f"Reverse complement:{reverse_complement(dna)}")
    print(f"RNA transcript:     {transcribe(dna)}")


if __name__ == "__main__":
    main()
