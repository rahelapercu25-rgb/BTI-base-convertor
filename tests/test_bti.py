import unittest
from src.arithmetic import add_in_base, sub_in_base
from src.converter import convert_base

class TestBTI(unittest.TestCase):
    def test_bin_to_dec(self):
        out = convert_base("1011.101", 2, 10)
        self.assertAlmostEqual(out["decimal"], 11.625)

    def test_hex_add(self):
        self.assertEqual(add_in_base("1A.4", "0.C", 16)["result"], "1B")

    def test_bin_sub_neg(self):
        self.assertEqual(sub_in_base("100", "111", 2)["result"], "-11")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            convert_base("19", 2, 10)

if __name__ == "__main__":
    unittest.main()
