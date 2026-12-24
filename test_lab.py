import unittest
from lab import *


class LabTests(unittest.TestCase):
    def test_novelty(self):
        self.assertGreater(novelty_gain([['a'], ['b']], alpha=.5, cutoff=2), novelty_gain([['a'], ['a']], alpha=.5, cutoff=2))
    def test_cutoff(self):
        self.assertEqual(novelty_gain([['a'], ['b']], alpha=.5, cutoff=1), 1)
    def test_duplicates_once(self):
        self.assertEqual(novelty_gain([['x', 'x'], ['x']], alpha=1, cutoff=2), 1)
    def test_invalid_alpha(self):
        with self.assertRaises(ValueError):
            novelty_gain([], alpha=2, cutoff=0)
