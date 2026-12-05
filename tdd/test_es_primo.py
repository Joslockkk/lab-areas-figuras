import unittest
from es_primo import es_primo


class PruebasEsPrimo(unittest.TestCase):
    def test_primos(self):
        for n in [2, 3, 5, 7, 11, 13, 97]:
            with self.subTest(n=n):
                self.assertTrue(es_primo(n))

    def test_no_primos(self):
        for n in [4, 9, 15, 100]:
            with self.subTest(n=n):
                self.assertFalse(es_primo(n))

    def test_casos_limite(self):
        for n in [-7, 0, 1]:
            with self.subTest(n=n):
                self.assertFalse(es_primo(n))


if __name__ == "__main__":
    unittest.main()
