# Topik 1.6: Error handling

**Navigasi:** [<< Previous: 1.5 Struktur data](../1.5-struktur-data/README.md) | [Daftar isi](../../README.md) | [Next: 1.7 OOP >>](../1.7-oop/README.md)

**Tujuan:** program bisa gagal dengan pesan yang jelas, dan kamu bisa membaca serta menangani error tanpa menyembunyikannya.

**Prasyarat:** Topik 1.1 sampai 1.5.
**Kode latihan:** [`tes.py`](./tes.py) · **Catatan:** [`catatan.md`](./catatan.md)

> `tes.py` sengaja error. Isinya untuk latihan membaca traceback, bukan contoh aplikasi.

---

## 1. Kenapa ini ada

Program selalu bisa gagal: input bukan angka, key tidak ada, file hilang, network putus. Tanpa handling, satu error menghentikan seluruh program. Dengan handling, kamu bisa memilih: pulihkan, beri pesan yang jelas, atau berhenti dengan rapi.

```
main
 └── a()
      └── b()  <- error di sini
           |
           v
   naik mencari try/except
           |
   tidak ada -> traceback -> program berhenti
```

**Exception** adalah object yang dilempar saat ada masalah. **Raise** artinya melempar. **Catch** artinya menangkap.

---

## 2. Dua waktu error

| Waktu | Contoh | Bisa ditangkap `try`? |
|---|---|---|
| Sebelum jalan (compile) | `SyntaxError`, `IndentationError` | tidak, pada file normal file tidak pernah dieksekusi |
| Saat jalan (runtime) | `ValueError`, `KeyError`, `TypeError` | ya |

`SyntaxError` terjadi saat Python mengubah teks menjadi bytecode. Program belum mulai, jadi tidak ada `try` yang bisa menangkapnya. Perbaiki sintaksnya.

---

## 3. Sintaks

```python
try:
    hasil = operasi_berisiko()
except ValueError:
    ...
except (TypeError, KeyError) as e:
    ...
except Exception as e:
    ...
else:
    ...
finally:
    ...
```

| Blok | Kapan jalan |
|---|---|
| `try` | selalu dicoba |
| `except X` | saat `X` dilempar di dalam `try` |
| `except (A, B)` | saat `A` atau `B` dilempar |
| `as e` | mengikat object exception ke nama `e` |
| `else` | saat `try` selesai tanpa exception |
| `finally` | selalu, apa pun hasilnya |
| `raise` | melempar exception |
| `raise ValueError("...")` | melempar exception baru dengan pesan |
| `raise` tanpa argumen | melempar ulang exception yang sedang ditangani |
| `raise X from e` | melempar dengan cause, untuk chaining |

Urutan `except` penting: handler pertama yang cocok menang. Taruh yang **spesifik** dulu, yang umum belakangan.

### Exception yang sering ditemui

| Exception | Kapan muncul |
|---|---|
| `ValueError` | tipe benar, nilai salah: `int("abc")` |
| `TypeError` | tipe salah: `"10" / 2` |
| `KeyError` | key dict tidak ada: `d["x"]` |
| `IndexError` | index list di luar rentang: `a[10]` |
| `ZeroDivisionError` | pembagian dengan nol |
| `FileNotFoundError` | file tidak ada |
| `AttributeError` | object tidak punya attribute: `"x".append(1)` |
| `NameError` | nama belum didefinisikan |
| `KeyboardInterrupt` | user menekan Ctrl+C, bukan subclass `Exception` |

Hierarki singkat:

```
BaseException
├── SystemExit
├── KeyboardInterrupt
└── Exception
    ├── ValueError
    ├── TypeError
    ├── KeyError
    ├── IndexError
    ├── ZeroDivisionError
    └── OSError
        └── FileNotFoundError
```

`except Exception` tidak menangkap `KeyboardInterrupt` dan `SystemExit`. `except:` tanpa tipe menangkap keduanya, dan itu biasanya bukan yang kamu mau.

---

## 4. Contoh beranotasi

### Contoh 1: menangkap satu error

```python
try:
    angka = int("abc")
except ValueError as e:
    print("input bukan angka:", e)
```

Output:

```
input bukan angka: invalid literal for int() with base 10: 'abc'
```

- `int("abc")` melempar `ValueError`.
- `as e` menyimpan object exception.
- `str(e)` adalah pesannya. Kalau tidak ditangkap, program berhenti dan mencetak traceback.

### Contoh 2: beberapa `except`

```python
def bagi(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    except TypeError as e:
        print("tipe salah:", e)
        return None
```

`bagi(10, 0)` mengembalikan `None`. `bagi("10", 2)` mencetak pesan tipe salah dan mengembalikan `None`.

Di REPL, `bagi(10, 0)` tidak mencetak apa pun karena hasilnya `None`. REPL hanya menampilkan hasil yang bukan `None`.

### Contoh 3: `else` dan `finally`

```python
def proses(teks):
    try:
        angka = int(teks)
    except ValueError:
        print("gagal:", teks)
    else:
        print("berhasil:", angka)
    finally:
        print("selesai")
```

```
>>> proses("10")
berhasil: 10
selesai
>>> proses("abc")
gagal: abc
selesai
```

- `else` hanya jalan kalau `try` tidak melempar exception.
- `finally` selalu jalan, termasuk saat ada `return` atau error yang tidak tertangkap.

`finally` dipakai untuk membersihkan resource: menutup file, melepas lock, menutup koneksi. Nanti ada `with` yang lebih ringkas, tapi `finally` adalah dasarnya.

### Contoh 4: melempar error sendiri

```python
def set_umur(umur):
    if umur < 0:
        raise ValueError(f"umur tidak boleh negatif: {umur}")
    return umur
```

Pesan yang jelas lebih berguna daripada `raise Exception("error")`. Sebut apa yang salah dan nilai apa yang diterima.

### Contoh 5: EAFP vs LBYL

**LBYL** = Look Before You Leap. Cek dulu, baru lakukan.

```python
d = {"a": 1}
if "b" in d:
    print(d["b"])
else:
    print("tidak ada")
```

**EAFP** = Easier to Ask Forgiveness than Permission. Coba dulu, tangani kalau gagal.

```python
try:
    print(d["b"])
except KeyError:
    print("tidak ada")
```

Keduanya benar. EAFP lebih umum di Python dan lebih aman saat ada concurrency, karena kondisi bisa berubah antara cek dan aksi. Untuk kasus sederhana seperti ini, `d.get("b", "tidak ada")` lebih ringkas.

### Contoh 6: `finally` tidak menelan exception

```python
try:
    print("1. Mulai proses")
    x = 1 / 0
finally:
    print("2. Finally tetap jalan")
```

Output:

```
1. Mulai proses
2. Finally tetap jalan
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

`finally` membersihkan resource, lalu exception tetap naik. Kalau kamu ingin menangani error, tambahkan `except`; `finally` bukan penangkap.

### Contoh 7: menyimpan pesan sebelum `e` hilang

```python
pesan_error = None
try:
    angka = int("abc")
except ValueError as e:
    pesan_error = str(e)
print("Pesan tersimpan:", pesan_error)
```

Output:

```
Pesan tersimpan: invalid literal for int() with base 10: 'abc'
```

Nama `e` dihapus setelah blok `except` untuk memutus reference cycle. Simpan `str(e)` atau pesan lain di dalam blok kalau masih dibutuhkan.

---

## 5. Membaca traceback

```python
def a():
    b()

def b():
    1 / 0

a()
```

```
Traceback (most recent call last):
  File "contoh.py", line 7, in <module>
    a()
  File "contoh.py", line 2, in a
    b()
  File "contoh.py", line 5, in b
    1 / 0
ZeroDivisionError: division by zero
```

Cara membacanya:

1. **Baris terakhir** adalah jenis dan pesan error: `ZeroDivisionError: division by zero`.
2. Naik satu blok: file, baris, dan kode yang gagal, yaitu baris 5 di `b`.
3. Blok di atasnya adalah pemanggil: `a` memanggil `b`, lalu module memanggil `a`.
4. "Most recent call last" berarti frame paling bawah adalah tempat kejadian.

Baca dari bawah ke atas. Di Python 3.11+ ada penanda `~~~~^^^^` yang menunjukkan bagian ekspresi yang gagal.

Contoh dari `tes.py`:

```python
x = 10
y = 0
print(x/y)
```

```
Traceback (most recent call last):
  File ".../tes.py", line 3, in <module>
    print(x/y)
          ~^~
ZeroDivisionError: division by zero
```

---

## 6. Di bawah hood

- Exception adalah object. `ValueError("...")` membuat instance class `ValueError`.
- Saat `raise`, Python menghentikan alur normal dan mencari `try` terdekat di call stack.
- Jika tidak ada, interpreter mencetak traceback dan menghentikan process.
- **Traceback** adalah foto call stack saat error: nama function, file, baris, dan frame.
- `finally` dijalankan saat stack di-unwind, sebelum exception diteruskan ke pemanggil.
- `raise X from e` menyimpan `e` sebagai `__cause__`, sehingga traceback menunjukkan "The above exception was the direct cause...". Ini **exception chaining**.

```
b() raise
   |
   v
a() tidak punya try -> terus naik
   |
   v
main punya try -> ditangkap, alur normal lanjut
```

Kalau tidak ditangkap:

```
b() raise -> a() -> main -> interpreter
                              |
                              v
                        traceback + exit
```

---

## 7. Biaya

| Situasi | Biaya |
|---|---|
| `try` tanpa exception | hampir gratis di Python 3.11+ |
| `raise` dan unwind stack | mahal relatif, membangun traceback |
| Exception di loop panas | bisa jadi bottleneck |
| Menangkap lalu diam | bug tersembunyi, biaya debugging tinggi |
| Logging exception | I/O, tapi sering perlu |

Aturan praktis: `try` untuk hal yang memang bisa gagal, bukan untuk mengatur alur normal. Jangan takut memakai `try`, tapi jangan memakai exception sebagai pengganti `if` di loop besar. Ukur kalau ragu.

---

## 8. Jebakan umum

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| `except:` tanpa tipe | menangkap `KeyboardInterrupt` dan `SystemExit` | `except Exception:` atau tipe spesifik |
| `except Exception: pass` | error hilang, bug misterius | log, atau `raise` ulang |
| Urutan `except` salah | handler umum menangkap duluan | spesifik dulu, umum belakangan |
| Terlalu luas | `TypeError` dari bug kode ikut tertutup | tangkap yang memang bisa dipulihkan |
| Exception untuk alur normal | lambat dan sulit dibaca | cek kondisi, atau `get` |
| `return` di `finally` | menimpa return atau exception sebelumnya | hindari `return` di `finally` |
| Mengira `SyntaxError` bisa ditangkap | file tidak jalan sama sekali | perbaiki sintaks |
| `assert` untuk validasi input | hilang saat `python -O` | `raise ValueError` |
| Lupa `raise` saat re-raise | error asli hilang | `raise` tanpa argumen |
| Memakai `e` setelah blok `except` | `NameError` | simpan `pesan = str(e)` di dalam blok |
| `except TypeError` untuk input user | bug kode ikut tertutup | `ValueError` untuk validasi nilai |
| `try` terlalu lebar | error dari baris lain ikut tertangkap | kecilkan blok `try` |

Custom exception class butuh OOP, jadi dibahas di **1.7**. Untuk sekarang, `ValueError`, `TypeError`, dan `RuntimeError` sudah cukup.

## 9. Ringkasan

| Situasi | Respons | Alasan |
|---|---|---|
| Operasi bisa gagal | `try` + `except` spesifik | pulihkan atau beri pesan jelas |
| Validasi nilai user | `raise ValueError` | `assert` hilang saat `python -O` |
| Cek dulu baru aksi | LBYL | cukup untuk kasus sederhana |
| Coba dulu, tangani gagal | EAFP | lebih umum di Python, aman dengan concurrency |
| Jalankan kode saat sukses | `else` | tidak jalan kalau ada exception |
| Bersihkan resource | `finally` | selalu jalan, jangan taruh `return` di sini |
| Teruskan error asli | `raise` tanpa argumen | re-raise tanpa kehilangan traceback |
| Tambah konteks error | `raise X from e` | exception chaining |
| Baca error | baris terakhir traceback | lalu naik ke frame pemanggil |
| `SyntaxError` | perbaiki teks | tidak bisa ditangkap `try` |

Glossary singkat:

| Istilah | Arti |
|---|---|
| **Exception** | Object yang dilempar saat ada masalah |
| **Raise** | Melempar exception |
| **Catch** | Menangkap exception dengan `except` |
| **Traceback** | Foto call stack saat error: file, baris, dan fungsi |
| **Unwind** | Proses keluar dari frame saat exception naik mencari handler |
| **Chaining** | Menyimpan exception asli sebagai `__cause__` |
| **Handler** | Blok `except` yang menangani jenis exception tertentu |

Aturan urutan: handler spesifik dulu, yang umum belakangan. `except Exception` tidak menangkap `KeyboardInterrupt` dan `SystemExit`.

---

---

## 10. Latihan (opsional)

**Wajib:** ketik dan jalankan ketujuh contoh di atas.

**Opsional, tanpa deadline:**

1. Buat `bagi(a, b)` yang menangani `ZeroDivisionError` dan `TypeError`, kembalikan `None` kalau gagal.
2. Buat file yang sengaja error, jalankan, lalu tulis jenis error, file, dan baris dari traceback.
3. Buat validasi umur dengan `raise ValueError` dan pesan yang menyebut nilai input.
4. Bandingkan EAFP dan LBYL untuk mengambil key dict.
5. Buat contoh `finally` yang tetap jalan saat exception dilempar.
6. Tangkap `ValueError` dari `int()`, simpan pesannya ke variabel, lalu cetak setelah blok `except`.

Tidak perlu dikumpulkan.

---

## 11. Checklist

- [ ] Bisa membaca traceback dari baris terakhir.
- [ ] Bisa membedakan `SyntaxError` dan runtime error.
- [ ] Bisa memilih `except` spesifik vs umum.
- [ ] Bisa menjelaskan `else` dan `finally`.
- [ ] Bisa menjelaskan kenapa bare `except:` berbahaya.
- [ ] Bisa melempar error sendiri dengan pesan yang jelas.
- [ ] Bisa menjelaskan kenapa `e` tidak bisa dipakai setelah blok `except`.

---

## 12. Referensi resmi

- Error dan exception: <https://docs.python.org/3/tutorial/errors.html>
- Daftar exception: <https://docs.python.org/3/library/exceptions.html>
- Execution model, exceptions: <https://docs.python.org/3/reference/executionmodel.html#exceptions>
- EAFP: <https://docs.python.org/3/glossary.html#term-EAFP>

---

**Navigasi:** [<< Previous: 1.5 Struktur data](../1.5-struktur-data/README.md) | [Daftar isi](../../README.md) | [Next: 1.7 OOP >>](../1.7-oop/README.md)
