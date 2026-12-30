import unittest

from filament import cost


class CostTests(unittest.TestCase):
    def test_standard_spool(self):
        self.assertAlmostEqual(cost(125, 20), 2.50)

    def test_half_kilo(self):
        self.assertAlmostEqual(cost(125, 12, 500), 3)

    def test_empty_print(self):
        self.assertEqual(cost(0, 20), 0)

    def test_invalid_inputs(self):
        for values in [(-1, 20, 500), (1, -2, 500), (1, 20, 0), (float("nan"), 20, 500)]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                cost(*values)
