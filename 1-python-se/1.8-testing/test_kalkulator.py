import unittest

from kalkulator import bagi, tambah

class TestKalkulator(unittest.TestCase):
    def test_tambah_bilangan_bulat(self):
        hasil = tambah(2, 3)
        self.assertEqual(hasil, 5)

    def test_tambah_bilangan_negatif(self):
        hasil = tambah(-2, -3)
        self.assertEqual(hasil, -5)

    def test_bagi_normal(self):
        hasil = bagi(10, 2)
        self.assertEqual(hasil, 5)

    def test_bagi_dengan_nol(self):
        with self.assertRaises(ValueError):
            bagi(10, 0)

if __name__ == "__main__":
    unittest.main()
