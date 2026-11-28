import unittest

from total import total


class PruebasTotal(unittest.TestCase):
    def test_menor(self):
        self.assertEqual(total(99), 99)

    def test_umbral(self):
        self.assertEqual(total(100), 90)

    def test_mayor(self):
        self.assertEqual(total(101), 91)

    def test_negativo(self):
        with self.assertRaises(ValueError):
            total(-1)
