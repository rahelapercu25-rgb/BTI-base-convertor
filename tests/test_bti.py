import unittest
from src.converter import convert_base

class TestConverter(unittest.TestCase):
    def test_bin_to_dec(self):
        out = convert_base("1011.101", 2, 10)
        self.assertAlmostEqual(out["decimal"], 11.625)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            convert_base("19", 2, 10)

if __name__ == "__main__":
    unittest.main()
