# Catatan: 1.6 Error handling

> Ditulis ulang oleh mentor dari log sesi. Silakan koreksi dan tambah sendiri.

---

## Yang dikerjakan

- Tujuh contoh materi diketik dan dijalankan di REPL.
- Enam latihan opsional dikerjakan.
- `tes.py` dibuat untuk latihan membaca traceback.
- Python 3.13.5.

---

## Praktik contoh materi

### 1. `try` / `except ValueError`

```python
>>> try:
...     angka = int("abc")
... except ValueError as e:
...     print("input bukan angka:", e)
...
input bukan angka: invalid literal for int() with base 10: 'abc'
```

### 2. `bagi` dengan dua `except`

```python
>>> def bagi(a, b):
...     try:
...         return a/b
...     except ZeroDivisionError:
...         return None
...     except TypeError as e:
...         print("tipe salah:", e)
...         return None
...
>>> bagi(10, 0)
>>> bagi("10", 2)
tipe salah: unsupported operand type(s) for /: 'str' and 'int'
```

`bagi(10, 0)` tidak mencetak apa pun karena hasilnya `None`. REPL tidak menampilkan `None`.

### 3. `else` dan `finally`

```python
>>> def proses(teks):
...     try:
...         angka = int(teks)
...     except ValueError:
...         print("gagal:", teks)
...     else:
...         print("berhasil:", angka)
...     finally:
...         print("selesai")
...
>>> proses("10")
berhasil: 10
selesai
>>> proses("abc")
gagal: abc
selesai
```

### 4. `raise ValueError`

```python
>>> def set_umur(umur):
...     if umur < 0:
...         raise ValueError(f"umur tidak boleh negatif: {umur}")
...     return umur
...
>>> set_umur(-1)
Traceback (most recent call last):
  File "<python-input-9>", line 1, in <module>
    set_umur(-1)
    ~~~~~~~~^^^^
  File "<python-input-7>", line 3, in set_umur
    raise ValueError(f"umur tidak boleh negatif: {umur}")
ValueError: umur tidak boleh negatif: -1
```

### 5. EAFP dan LBYL

```python
>>> d = {"a": 1}
>>> if "b" in d:
...     print(d["b"])
... else:
...     print("tidak ada")
...
tidak ada
>>> try:
...     print(d["b"])
... except KeyError:
...     print("tidak ada")
...
tidak ada
```

### 6. `finally` saat error

```python
>>> try:
...     print("1. Mulai proses")
...     x = 1 / 0  # Memicu ZeroDivisionError
... finally:
...     print("2. Finally tetap jalan (bersih-bersih)")
...
1. Mulai proses
2. Finally tetap jalan (bersih-bersih)
Traceback (most recent call last):
  File "<python-input-8>", line 3, in <module>
    x = 1 / 0  # Memicu ZeroDivisionError
        ~~^~~
ZeroDivisionError: division by zero
```

`finally` tetap jalan, lalu exception tetap naik. `finally` bukan penangkap.

### 7. Menyimpan pesan error

```python
>>> pesan_error = None
...
... try:
...     angka = int("abc")
... except ValueError as e:
...     pesan_error = str(e)
...
... print("Pesan tersimpan:", pesan_error)
...
Pesan tersimpan: invalid literal for int() with base 10: 'abc'
```

`e` dihapus setelah blok `except`. Menyimpan `str(e)` di dalam blok adalah pola yang benar.

---

## Latihan opsional

### 1. `bagi` dengan tuple exception

```python
>>> def bagi(a, b):
...     try:
...         return a/b
...     except (ZeroDivisionError, TypeError):
...         return None
...
>>> print(bagi(10,2))
5.0
>>> print(bagi(10,0))
None
>>> print(bagi(10,"a"))
None
```

### 2. Traceback dari file

Isi `tes.py`:

```python
x = 10
y = 0
print(x/y)
```

Hasil:

```
Traceback (most recent call last):
  File "/home/berd/ai-ml-roadmap-bahasa/1-python-se/1.6-error-handling/tes.py", line 3, in <module>
    print(x/y)
          ~^~
ZeroDivisionError: division by zero
```

### 3. Validasi umur

```python
>>> def cek_umur(umur):
...     if umur < 0:
...         raise ValueError(f"Umur tidak valid: {umur}")
...     return umur
...
>>> print(cek_umur(20))
20
>>> print(cek_umur(-5))
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    print(cek_umur(-5))
          ~~~~~~~~^^^^
  File "<python-input-0>", line 3, in cek_umur
    raise ValueError(f"Umur tidak valid: {umur}")
ValueError: Umur tidak valid: -5
```

### 4. EAFP dan LBYL pada dict

```python
>>> user = {"nama": "Berd"}
>>> try:
...     umur = user["umur"]
... except KeyError:
...     umur = 0
...
>>> if "umur" in user:
...     umur = user["umur"]
... else:
...     umur = 0
...
```

Kedua versi menghasilkan `umur = 0`. Versi EAFP lebih ringkas, versi LBYL lebih eksplisit.

### 5. `finally` yang tetap jalan

```python
>>> try:
...     print("1. Mulai proses")
...     x = 1 / 0
... finally:
...     print("2. Finally tetap jalan (bersih-bersih)")
...
1. Mulai proses
2. Finally tetap jalan (bersih-bersih)
Traceback (most recent call last):
  File "<python-input-8>", line 3, in <module>
    x = 1 / 0
        ~~^~~
ZeroDivisionError: division by zero
```

### 6. Menyimpan pesan error

Sudah dikerjakan di contoh 7. Hasil benar.

---

## Hasil latihan opsional

| No | Latihan | Hasil |
|---|---|---|
| 1 | `bagi` dengan tuple exception | benar |
| 2 | Traceback dari `tes.py` | benar, `ZeroDivisionError` di baris 3 |
| 3 | Validasi umur | benar, `ValueError` dengan pesan jelas |
| 4 | EAFP dan LBYL | benar, keduanya memberi `0` |
| 5 | `finally` saat error | benar, cleanup jalan lalu traceback |
| 6 | Simpan pesan error | benar, `str(e)` disimpan di dalam `except` |

---

## Pelajaran dari praktik

| Kejadian | Pelajaran |
|---|---|
| `bagi(10, 0)` tidak mencetak apa pun | hasilnya `None`, REPL tidak menampilkan `None` |
| `finally` tetap jalan lalu traceback muncul | `finally` membersihkan, bukan menangkap |
| `e` dipakai setelah `except` | `NameError`, simpan `str(e)` di dalam blok |
| `~~~~^^^^` di traceback | Python 3.11+ menunjuk bagian ekspresi yang gagal |
| `tes.py` sengaja error | file latihan traceback, jangan dijalankan sebagai aplikasi |
| `except TypeError` menangkap `bagi(10, "a")` | di kode nyata, `TypeError` sering bug kode, bukan input user |
| `try` di `bagi` hanya berisi `a/b` | blok `try` yang sempit lebih aman |

---

## Yang sudah dipahami

- `try` mencoba, `except` menangkap tipe tertentu.
- `else` jalan kalau tidak ada exception, `finally` selalu jalan.
- `raise` melempar error sendiri dengan pesan yang jelas.
- EAFP dan LBYL sama-sama sah, pilih sesuai konteks.
- Traceback dibaca dari bawah: jenis error, pesan, baris kejadian, lalu pemanggil.
- `SyntaxError` tidak bisa ditangkap karena program belum jalan.
- `except Exception` tidak menangkap `KeyboardInterrupt`.
- `e` dihapus setelah blok `except`.
- `finally` tidak menelan exception.
- `assert` bukan alat validasi input.

## Pertanyaan terbuka

- Bagaimana membuat custom exception class? (1.7 OOP)
- Bagaimana exception chaining bekerja persisnya? (`raise ... from ...`)
- Bagaimana mencatat error ke log file? (nanti, logging)
- Kapan perlu retry dengan backoff? (Phase 2, network)
- Apakah `try` mahal di loop panas? (ukur di Phase 9)
- Apa itu `ExceptionGroup` di Python 3.11+? (advanced, nanti)

## Berikutnya

Topik 1.7 OOP: `class`, `object`, `__init__`, method, attribute, dan custom exception.
