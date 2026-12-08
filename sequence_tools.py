"""Basic DNA sequence utilities for learning bioinformatics."""

_VALID_BASES = set("ACGT")
_COMPLEMENT = str.maketrans("ACGT", "TGCA")


def validate_dna(sequence: str) -> str:
    """Return a normalized DNA sequence or raise ValueError."""
    if not isinstance(sequence, str):
        raise TypeError("sequence must be a string")
    normalized = "".join(sequence.split()).upper()
    if not normalized:
        raise ValueError("sequence cannot be empty")
    invalid = sorted(set(normalized) - _VALID_BASES)
    if invalid:
        raise ValueError(f"invalid DNA character(s): {', '.join(invalid)}")
    return normalized


def gc_content(sequence: str) -> float:
    """Return the GC percentage of a DNA sequence, from 0 to 100."""
    dna = validate_dna(sequence)
    return (dna.count("G") + dna.count("C")) / len(dna) * 100


def reverse_complement(sequence: str) -> str:
    """Return the reverse complement of a DNA sequence."""
    dna = validate_dna(sequence)
    return dna.translate(_COMPLEMENT)[::-1]


def transcribe(sequence: str) -> str:
    """Transcribe a DNA coding strand into RNA by replacing T with U."""
    dna = validate_dna(sequence)
    return dna.replace("T", "U")
