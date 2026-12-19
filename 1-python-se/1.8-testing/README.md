# Topik 1.8: Testing dengan `assert` dan `unittest`

**Navigasi:** [<< Previous: 1.7 OOP](../1.7-oop/README.md) | [Daftar isi](../../README.md) | [Next: 1.9 Git workflow >>](../1.9-git-workflow/README.md)

**Tujuan:** menulis test otomatis yang cepat, isolated, dan bisa dipercaya.

**Prasyarat:** Topik 1.1 sampai 1.7.
**Kode:** [`kalkulator.py`](./kalkulator.py), [`test_kalkulator.py`](./test_kalkulator.py), [`latihan/`](./latihan/)

Materi ini memakai `unittest` bawaan Python. `pip` dan `venv` baru dibahas di 1.11, jadi belum perlu install apa pun. Setelah environment siap, pytest bisa dipakai sebagai alternatif yang lebih ringkas.

Git workflow tidak dibahas di sini. Topik itu menjadi 1.9.

---

## 1. Kenapa test ada

Kode berubah. Fitur baru bisa merusak fitur lama tanpa kamu sadar. Test adalah kode yang memeriksa perilaku kode lain secara otomatis.

```
ubah kode
   |
   v
jalankan test
   |
   +--> OK   -> perilaku yang diuji masih sesuai
   |
   +--> FAIL -> ada yang berubah, atau test-nya yang salah
```

Tanpa test:

```
fitur A jalan -> ubah kode -> fitur A rusak -> baru sadar di production
```

Dengan test:

```
fitur A jalan -> ubah kode -> test A gagal -> sadar sebelum commit
```

Test bukan bukti bebas bug. Test adalah jaring pengaman untuk perilaku yang kamu anggap penting.

---

## 2. Istilah inti

| Istilah | Arti |
|---|---|
| **Test** | Kode yang memeriksa perilaku kode lain |
| **Assertion** | Pernyataan yang harus benar, kalau salah test gagal |
| **Test case** | Satu skenario yang diuji |
| **Test suite** | Kumpulan test |
| **Unit test** | Test untuk satu unit kecil, biasanya satu function atau satu class |
| **Regression** | Bug lama yang muncul lagi setelah perubahan |
| **Fixture** | Persiapan state sebelum test, misalnya `setUp` |
| **Deterministic** | Input sama menghasilkan hasil sama, tanpa acak atau waktu asli |
| **Isolation** | Test tidak bergantung pada test lain |

---

## 3. `assert`: cek cepat

**Assertion** adalah pernyataan yang kamu anggap benar. Kalau salah, Python melempar `AssertionError`.

```python
def tambah(a, b):
    return a + b


assert tambah(2, 3) == 5
assert tambah(-1, 1) == 0
print("semua assert lolos")
```

```
semua assert lolos
```

Kalau salah:

```python
assert tambah(2, 2) == 5, "2 + 2 seharusnya 4"
```

```
AssertionError: 2 + 2 seharusnya 4
```

### `assert` bisa dimatikan

```python
assert 1 == 2, "ini tidak jalan saat -O"
print("selesai")
```

```
$ python3 -O assert_off.py
selesai
```

Dengan `python3 -O`, semua statement `assert` dihapus. Karena itu:

| Pemakaian | Alat |
|---|---|
| Cek cepat saat eksperimen | `assert` |
| Validasi input production | `raise ValueError` |
| Test otomatis | `self.assertEqual` dan kawan-kawan |

Jangan pakai `assert` untuk memvalidasi input user. Di production, `assert` bisa hilang.

---

## 4. Test pertama dengan `unittest`

Struktur file:

```
1.8-testing/
├── kalkulator.py
├── test_kalkulator.py
└── latihan/
    ├── kalkulator.py
    ├── siswa.py
    ├── dompet.py
    └── test_latihan.py
```

`kalkulator.py`:

```python
def tambah(a, b):
    return a + b


def bagi(a, b):
    if b == 0:
        raise ValueError("pembagi tidak boleh nol")
    return a / b
```

`test_kalkulator.py`:

```python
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
```

Jalankan dari folder `1.8-testing/`:

```
$ python3 -m unittest -v
test_bagi_dengan_nol (test_kalkulator.TestKalkulator.test_bagi_dengan_nol) ... ok
test_bagi_normal (test_kalkulator.TestKalkulator.test_bagi_normal) ... ok
test_tambah_bilangan_bulat (test_kalkulator.TestKalkulator.test_tambah_bilangan_bulat) ... ok
test_tambah_bilangan_negatif (test_kalkulator.TestKalkulator.test_tambah_bilangan_negatif) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

### Bagian penting

| Bagian | Arti |
|---|---|
| `import unittest` | memuat test framework bawaan |
| `class TestKalkulator(unittest.TestCase)` | test class mewarisi `TestCase` |
| `def test_...` | method test, nama wajib diawali `test_` |
| `self.assertEqual(a, b)` | assertion: `a` harus sama dengan `b` |
| `self.assertRaises(ValueError)` | assertion: blok harus melempar `ValueError` |
| `if __name__ == "__main__":` | test hanya jalan otomatis saat file dieksekusi langsung |
| `unittest.main()` | menjalankan semua test di file itu |

`self` di test bukan object yang diuji. `self` adalah instance `TestKalkulator`. `assertEqual` adalah method yang diwarisi dari `unittest.TestCase`.

### Aturan penamaan

| Yang dicari `unittest` | Contoh |
|---|---|
| File test | `test_*.py` |
| Class test | `TestKalkulator` |
| Method test | `test_tambah_bilangan_bulat` |

Kalau nama method tidak diawali `test_`, method itu tidak dianggap test.

### Cara menjalankan

| Perintah | Arti |
|---|---|
| `python3 -m unittest -v` | jalankan test yang ditemukan di folder ini |
| `python3 -m unittest -v test_kalkulator` | jalankan satu file test |
| `python3 -m unittest -v test_kalkulator.TestKalkulator` | jalankan satu class test |
| `python3 -m unittest -v test_kalkulator.TestKalkulator.test_bagi_normal` | jalankan satu method test |
| `python3 test_kalkulator.py` | jalankan lewat main guard |
| `python3 -m unittest discover -s latihan -v` | cari test dari folder `latihan` |

### Test di folder `latihan/`

Dari `1.8-testing/`, perintah `python3 -m unittest -v` hanya menemukan 4 test di root. Delapan belas test di `latihan/` tidak ikut karena folder itu belum menjadi package.

Jalankan:

```
python3 -m unittest discover -s latihan -v
```

atau:

```
cd latihan
python3 -m unittest -v
```

Hasilnya 18 test:

```
----------------------------------------------------------------------
Ran 18 tests in 0.001s

OK
```

Topik package dan `__init__.py` dibahas di 1.11.

---

## 5. Arrange, Act, Assert

Pola test yang rapi:

```
Arrange -> siapkan data
Act     -> jalankan yang diuji
Assert  -> periksa hasilnya
```

```python
class TestKalkulator(unittest.TestCase):
    def test_tambah_bilangan_bulat(self):
        a = 2
        b = 3
        hasil = tambah(a, b)
        self.assertEqual(hasil, 5)
```

| Tahap | Isi |
|---|---|
| Arrange | `a = 2`, `b = 3` |
| Act | `hasil = tambah(a, b)` |
| Assert | `self.assertEqual(hasil, 5)` |

Kalau satu test punya banyak Arrange dan Assert, pecah menjadi beberapa test. Satu test sebaiknya punya satu alasan utama untuk gagal.

Contoh yang terlalu lebar:

```python
def test_operasi_dasar(self):
    self.assertEqual(tambah(2, 3), 5)
    self.assertEqual(kurang(10, 4), 6)
    self.assertEqual(kali(3, 4), 12)
    self.assertEqual(bagi(10, 2), 5.0)
```

Kalau test gagal, nama test hanya bilang "operasi dasar", bukan operasi mana yang salah. Lebih baik dipecah:

```python
def test_tambah(self):
    self.assertEqual(tambah(2, 3), 5)

def test_kurang(self):
    self.assertEqual(kurang(10, 4), 6)

def test_kali(self):
    self.assertEqual(kali(3, 4), 12)

def test_bagi(self):
    self.assertEqual(bagi(10, 2), 5.0)
```

---

## 6. `assertRaises`: menguji error

Kode yang benar tidak hanya mengembalikan hasil benar. Dia juga harus gagal dengan cara yang benar.

```python
def test_bagi_nol(self):
    with self.assertRaises(ValueError):
        bagi(10, 0)
```

`with` di sini menjalankan blok di dalamnya. `assertRaises` menangkap exception yang dilempar, lalu memeriksa tipenya. Kalau tidak ada exception, test gagal.

Tanpa `assertRaises`, test akan berhenti dengan `ERROR` karena `ValueError` tidak tertangkap.

| Assertion | Arti |
|---|---|
| `self.assertEqual(a, b)` | `a == b` |
| `self.assertTrue(x)` | `bool(x)` benar |
| `self.assertFalse(x)` | `bool(x)` salah |
| `self.assertIs(a, b)` | `a is b` |
| `self.assertIsNone(x)` | `x is None` |
| `self.assertIn(x, container)` | `x` ada di container |
| `self.assertRaises(Error)` | blok harus melempar `Error` |

---

## 7. `setUp`: state baru tiap test

Test harus **isolated**. Test A tidak boleh bergantung pada sisa state test B.

Contoh class yang punya state:

```python
class SaldoTidakCukup(ValueError):
    pass


class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def tambah(self, jumlah):
        self.saldo += jumlah

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            raise SaldoTidakCukup("Saldo tidak mencukupi")
        self.saldo -= jumlah
```

Test dengan `setUp`:

```python
import unittest

from dompet import Dompet, SaldoTidakCukup


class TestDompet(unittest.TestCase):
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
```

```
$ python3 -m unittest -v test_dompet
test_tambah (...) ... ok
test_tarik_berhasil (...) ... ok
test_tarik_gagal_saldo_tetap (...) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

`setUp` dijalankan **sebelum setiap** method test. Jadi `self.dompet` selalu baru. Kalau `test_tarik_berhasil` mengubah saldo, test lain tidak terpengaruh.

| Method | Kapan jalan |
|---|---|
| `setUp` | sebelum setiap test |
| `tearDown` | setelah setiap test |
| `setUpClass` | sekali sebelum semua test di class |
| `tearDownClass` | sekali setelah semua test di class |

Kita baru butuh `setUp`. `tearDown` dipakai kalau ada resource yang harus ditutup, misalnya file atau koneksi.

---

## 8. Membaca output gagal

Test yang sengaja salah:

```python
class TestSalah(unittest.TestCase):
    def test_harapan_tidak_cocok(self):
        hasil = 2 + 2
        self.assertEqual(hasil, 5)
```

```
$ python3 -m unittest -v test_salah
test_harapan_tidak_cocok (...) ... FAIL

======================================================================
FAIL: test_harapan_tidak_cocok (test_salah.TestSalah.test_harapan_tidak_cocok)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "test_salah.py", line 7, in test_harapan_tidak_cocok
    self.assertEqual(hasil, 5)
AssertionError: 4 != 5

----------------------------------------------------------------------
Ran 1 test in 0.001s

FAILED (failures=1)
```

Cara membacanya:

1. `FAIL` berarti assertion gagal.
2. Nama test menunjukkan skenario yang gagal.
3. `AssertionError: 4 != 5` menunjukkan nilai sebenarnya dan nilai harapan.
4. Baris menunjukkan assertion yang gagal.

| Status | Arti |
|---|---|
| `OK` | semua test lulus |
| `FAIL` | assertion tidak terpenuhi |
| `ERROR` | ada exception tak terduga, misalnya `NameError` atau `TypeError` |

Kalau test gagal, ada dua kemungkinan:

1. Kode yang diuji salah, perbaiki kode.
2. Test-nya yang salah, perbaiki test.

Jangan menghapus test hanya supaya hasilnya hijau. Test yang gagal adalah informasi.

---

## 9. Apa yang perlu dites

| Jenis kasus | Contoh |
|---|---|
| Happy path | `tambah(2, 3) == 5` |
| Boundary | `status(59)`, `status(60)`, `status(61)` |
| Input tidak valid | `bagi(10, 0)` melempar `ValueError` |
| Input kosong | `rata_rata([])` melempar `ValueError` |
| Perubahan state | saldo berkurang setelah `tarik` |
| State tidak berubah saat gagal | saldo tetap setelah `tarik` gagal |
| Tipe atau bentuk hasil | `len(tim) == 3` |

Tes **perilaku**, bukan cara implementasi. Kalau kamu mengganti isi function tetapi hasilnya sama, test seharusnya tetap lulus.

Contoh perilaku:

```
input -> output
input -> exception
state awal + aksi -> state akhir
```

Contoh implementasi yang terlalu detail:

```
function ini harus memanggil helper_x dua kali
list internal harus berisi urutan tertentu
```

Test seperti itu mudah rusak saat kode dirapikan, padahal perilakunya tidak berubah.

### Contoh boundary pada `Siswa`

```python
def test_status_di_bawah_batas(self):
    self.assertEqual(Siswa("Ayu", 59).status(), "Tidak Lulus")

def test_status_di_batas(self):
    self.assertEqual(Siswa("Berd", 60).status(), "Lulus")

def test_status_di_atas_batas(self):
    self.assertEqual(Siswa("Sari", 61).status(), "Lulus")
```

Batas `60` adalah kasus paling mudah salah. Selalu uji nilai tepat di bawah, tepat di batas, dan tepat di atas.

### Temuan: `assertIn` pada `Tim`

`Tim` dari 1.7 punya `__getitem__`, tetapi tidak punya `__contains__`.

```python
tim = Tim(["Berd", "Sari", "Ayu"])
self.assertIn("Berd", tim)
```

Test ini tetap lulus karena `in` jatuh ke **sequence protocol**: Python mencoba index 0, 1, 2 lewat `__getitem__` sampai `IndexError`. Ini konsekuensi dari dunder yang kamu buat di 1.7.

---

## 10. Ciri test yang baik

- Nama menjelaskan perilaku, bukan nama function.
- Satu test punya satu alasan utama untuk gagal.
- Tidak bergantung pada urutan test.
- Tidak berbagi state dengan test lain.
- Deterministic: tidak memakai waktu asli, random tanpa seed, atau network.
- Cepat, supaya sering dijalankan.
- Gagal dengan pesan yang cukup jelas.
- Menguji perilaku publik, bukan detail internal.
- Mencakup happy path, boundary, dan error.
- Tidak pernah lulus hanya karena tidak ada assertion.

Test yang tidak bisa gagal bukan tes.

---

## 11. Biaya dan batas

| Aspek | Konsekuensi |
|---|---|
| Menulis test | butuh waktu awal |
| Maintenance | requirement berubah, test ikut berubah |
| Test terlalu detail | brittle, sering gagal karena refactor |
| Test lambat | malas dijalankan |
| Test flaky | hasil berubah tanpa perubahan kode, kepercayaan hilang |
| Coverage tinggi | bukan jaminan benar, hanya garis yang dieksekusi |
| Test sedikit tapi penting | lebih berguna daripada banyak test lemah |

Prioritas: test untuk logika penting, perhitungan, validasi input, dan bug yang pernah terjadi. Jangan kejar 100% coverage.

---

## 12. Jebakan umum

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| Test tanpa assertion | selalu `OK`, tidak memeriksa apa pun | tambahkan `assertEqual` atau assertion lain |
| Test saling bergantung | lulus sendiri, gagal saat bersama | `setUp`, jangan pakai state global |
| State dibagi antar test | hasil berubah tergantung urutan | buat object baru di `setUp` |
| Hanya happy path | error tidak terdeteksi | tambah `assertRaises` dan boundary |
| Menguji implementasi | test rusak saat refactor | uji input dan output |
| Memakai waktu asli | test gagal di jam tertentu | pakai nilai tetap atau mock nanti |
| Memakai random tanpa seed | hasil tidak reproducible | seed atau nilai tetap |
| Network atau database di unit test | lambat dan flaky | pisahkan integration test |
| Menghapus test yang gagal | hijau palsu | perbaiki kode atau test |
| `except: pass` di test | error hilang | biarkan exception terlihat |
| `assert` untuk validasi production | hilang saat `python -O` | `raise ValueError` |
| Satu test terlalu besar | sulit tahu penyebab gagal | pecah per perilaku |

## 13. Ringkasan

| Kebutuhan | Pakai | Catatan |
|---|---|---|
| Cek cepat saat develop | `assert` | hilang di `python -O`, bukan untuk validasi input |
| Uji satu perilaku | satu method `test_` | satu alasan utama untuk gagal |
| Siapkan state tiap test | `setUp` | object baru, test tidak berbagi state |
| Bandingkan nilai | `assertEqual` | pesan gagal lebih jelas dari `assert` |
| Uji error | `assertRaises` | pastikan jenis exception yang benar |
| Cek keanggotaan | `assertIn` | lebih jelas dari `assertTrue(x in y)` |
| Jalankan test utama | `python3 -m unittest -v` | dijalankan dari folder test |
| Jalankan test latihan | `python3 -m unittest discover -s latihan -v` | discover otomatis |
| Hindari test flaky | deterministic + isolation | tanpa waktu asli, random tanpa seed, network |
| Cakupan kasus | happy path, boundary, error | coverage tinggi bukan jaminan benar |

Glossary singkat:

| Istilah | Arti |
|---|---|
| **Assertion** | Pernyataan yang harus benar, kalau salah test gagal |
| **Test case** | Satu skenario yang diuji |
| **Test suite** | Kumpulan test |
| **Fixture** | Persiapan state sebelum test |
| **Regression** | Bug lama yang muncul lagi setelah perubahan |
| **Deterministic** | Input sama menghasilkan hasil sama |
| **Isolation** | Test tidak bergantung pada test lain |
| **Flaky** | Hasil berubah tanpa perubahan kode |
| **Coverage** | Persentase baris kode yang dieksekusi test |

Test yang tidak bisa gagal bukan tes.

---

---

## 14. Latihan (opsional)

**Wajib:** ketik dan jalankan `kalkulator.py`, `test_kalkulator.py`, `dompet.py`, dan `test_dompet.py`.

**Construct yang dipakai di latihan:**

- `assert`
- `import unittest`
- `class TestX(unittest.TestCase)`
- `self.assertEqual`, `self.assertTrue`, `self.assertFalse`, `self.assertIn`
- `self.assertRaises`
- `setUp`
- `with`
- `if __name__ == "__main__": unittest.main()`
- `python3 -m unittest -v`
- `python3 -m unittest discover -s latihan -v`

Semua sudah diajarkan di atas.

**Opsional, tanpa deadline:**

1. Buat `kalkulator.py` dengan `tambah`, `kurang`, `kali`, dan `bagi`. `bagi` melempar `ValueError` kalau pembagi nol. Buat test untuk keempat function.
2. Tambah test `bagi(10, 0)` dengan `assertRaises(ValueError)`.
3. Buat `siswa.py` dengan class `Siswa` dan `status(batas=60)`. Test nilai 59, 60, dan 61.
4. Buat `dompet.py` dengan `Dompet` dan `SaldoTidakCukup`. Test tarik berhasil, tarik gagal, dan saldo tetap sama setelah gagal. Pakai `setUp`.
5. Buat `rata_rata(numbers)` yang melempar `ValueError` kalau list kosong. Test list normal, list satu item, dan list kosong.
6. Buat satu test yang sengaja gagal. Baca output, tentukan apakah kode atau test yang salah, lalu perbaiki.
7. Jalankan `python3 -m unittest -v`. Pastikan semua lulus. Tambah satu edge case lagi.
8. Ambil class `Tim` dari 1.7. Test `len(tim)`, `tim[1]`, dan `"Berd" in tim`.
9. Buat test yang memastikan `tarik` gagal tidak mengubah saldo.
10. Refactor satu test yang terlalu panjang menjadi beberapa test yang lebih kecil.

Tidak perlu dikumpulkan.

---

## 15. Checklist

- [ ] Bisa menjelaskan kenapa test otomatis lebih baik dari cek manual.
- [ ] Bisa menjelaskan apa itu assertion.
- [ ] Bisa menulis `assert` dan tahu kapan tidak boleh dipakai.
- [ ] Bisa membuat `unittest.TestCase` dengan method `test_`.
- [ ] Bisa menjalankan test dengan `python3 -m unittest -v`.
- [ ] Bisa menjelaskan `FAIL` vs `ERROR`.
- [ ] Bisa memakai `assertRaises`.
- [ ] Bisa memakai `setUp` untuk state baru tiap test.
- [ ] Bisa memilih kasus happy path, boundary, dan error.
- [ ] Bisa menjelaskan kenapa test tidak boleh bergantung urutan.
- [ ] Bisa menjelaskan kenapa coverage bukan jaminan benar.
- [ ] Bisa memecah satu test besar menjadi beberapa test kecil.

---

## 16. Referensi resmi

- `unittest`: <https://docs.python.org/3/library/unittest.html>
- `assert` statement: <https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement>
- `unittest.mock` nanti: <https://docs.python.org/3/library/unittest.mock.html>
- pytest, setelah environment siap: <https://docs.pytest.org/>
- coverage.py, nanti: <https://coverage.readthedocs.io/>

---

**Navigasi:** [<< Previous: 1.7 OOP](../1.7-oop/README.md) | [Daftar isi](../../README.md) | [Next: 1.9 Git workflow >>](../1.9-git-workflow/README.md)
