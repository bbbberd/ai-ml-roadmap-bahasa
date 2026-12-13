import unittest

from kalkulator import bagi, kali, kurang, rata_rata, tambah
from siswa import Siswa, Tim
from dompet import Dompet, SaldoTidakCukup


class TestKalkulator(unittest.TestCase):
    # Soal 1: operasi dasar
    def test_tambah(self):
        self.assertEqual(tambah(2, 3), 5)

    def test_kurang(self):
        self.assertEqual(kurang(10, 4), 6)

    def test_kali(self):
        self.assertEqual(kali(3, 4), 12)

    def test_bagi(self):
        self.assertEqual(bagi(10, 2), 5.0)

    # Soal 2: pembagian nol
    def test_bagi_nol(self):
        with self.assertRaises(ValueError):
            bagi(10, 0)

    # Soal 5 dan 10: rata_rata
    def test_rata_rata_normal(self):
        self.assertEqual(rata_rata([10, 20, 30]), 20.0)

    def test_rata_rata_satu_item(self):
        self.assertEqual(rata_rata([5]), 5.0)

    def test_rata_rata_kosong(self):
        with self.assertRaises(ValueError):
            rata_rata([])

    # Soal 7: edge case campuran tanda
    def test_rata_rata_campuran_tanda(self):
        self.assertEqual(rata_rata([-10, 10]), 0.0)


class TestSiswa(unittest.TestCase):
    # Soal 3: boundary value analysis
    def test_status_di_bawah_batas(self):
        self.assertEqual(Siswa("Ayu", 59).status(), "Tidak Lulus")

    def test_status_di_batas(self):
        self.assertEqual(Siswa("Berd", 60).status(), "Lulus")

    def test_status_di_atas_batas(self):
        self.assertEqual(Siswa("Sari", 61).status(), "Lulus")


class TestTim(unittest.TestCase):
    # Soal 8: dunder __len__, __getitem__, dan iterasi
    def test_len(self):
        tim = Tim(["Berd", "Sari", "Ayu"])
        self.assertEqual(len(tim), 3)

    def test_getitem(self):
        tim = Tim(["Berd", "Sari", "Ayu"])
        self.assertEqual(tim[1], "Sari")

    def test_contains(self):
        tim = Tim(["Berd", "Sari", "Ayu"])
        self.assertIn("Berd", tim)


class TestDompet(unittest.TestCase):
    # Soal 4 dan 9: state bersih dan state tetap saat gagal
    def setUp(self):
        self.dompet = Dompet(100)

    def test_tarik_berhasil(self):
        self.dompet.tarik(40)
        self.assertEqual(self.dompet.saldo, 60)

    def test_tarik_gagal_saldo_tetap(self):
        with self.assertRaises(SaldoTidakCukup):
            self.dompet.tarik(150)
        self.assertEqual(self.dompet.saldo, 100)

    def test_tambah(self):
        self.dompet.tambah(50)
        self.assertEqual(self.dompet.saldo, 150)


if __name__ == "__main__":
    unittest.main()
