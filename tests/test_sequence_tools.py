import unittest
from sequence_tools import gc_content, reverse_complement, transcribe, validate_dna


class SequenceToolsTests(unittest.TestCase):
    def test_validate_normalizes_case_and_whitespace(self):
        self.assertEqual(validate_dna(" ac gt\n"), "ACGT")

    def test_validate_rejects_invalid_base(self):
        with self.assertRaises(ValueError):
            validate_dna("ACNX")

    def test_gc_content(self):
        self.assertAlmostEqual(gc_content("AGCT"), 50.0)

    def test_reverse_complement(self):
        self.assertEqual(reverse_complement("AAGC"), "GCTT")

    def test_transcription(self):
        self.assertEqual(transcribe("ATGC"), "AUGC")


if __name__ == "__main__":
    unittest.main()
