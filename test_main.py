import unittest

from main import ENTRY, validate


class EntryTest(unittest.TestCase):
    def test_entry_length(self):
        self.assertEqual(len(ENTRY), 586)

    def test_validate_accepts_entry(self):
        self.assertTrue(validate(ENTRY))

    def test_validate_rejects_too_long(self):
        with self.assertRaises(ValueError):
            validate("x" * 1001)

    def test_validate_rejects_empty(self):
        with self.assertRaises(ValueError):
            validate("")

    def test_key_fragments_present(self):
        for fragment in (
            "The Brave Chair",
            "SPIN FIRST. CUT LATER.",
            "Scissors stay down until he asks",
            "I ask $14",
            "Poster number 328",
        ):
            self.assertIn(fragment, ENTRY)


if __name__ == "__main__":
    unittest.main()
