import unittest

from oss_library.line_fits import line_fits


class LineFitsTest(unittest.TestCase):
    def test_empty_string(self):
        self.assertTrue(line_fits("", 1))

    def test_zero_limit(self):
        self.assertTrue(line_fits("", 0))
        self.assertFalse(line_fits("a", 0))

    def test_exact_limit(self):
        self.assertTrue(line_fits("abcd", 4))

    def test_one_over(self):
        self.assertFalse(line_fits("abcde", 4))


if __name__ == "__main__":
    unittest.main()
