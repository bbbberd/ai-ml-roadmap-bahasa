# Topik 1.4: Functions

**Navigasi:** [<< Previous: 1.3 Control flow](../1.3-kontrol-alur/README.md) | [Daftar isi](../../README.md) | [Next: 1.5 Struktur data >>](../1.5-struktur-data/README.md)

**Tujuan:** membungkus logika supaya bisa dipakai ulang, diberi nama, dan diuji.

**Prasyarat:** Topik 1.3.
**Kode latihan:** [`nilai_fungsi.py`](./nilai_fungsi.py), [`default_arg.py`](./default_arg.py) · **Catatan:** [`catatan.md`](./catatan.md)

---

## 1. Kenapa ini ada

Aturan yang sama (misal `>= 60`) sering muncul di beberapa tempat. Kalau aturannya berubah, kamu harus mengubah semuanya dan mudah ada yang terlewat. Fungsi membuat aturan itu hidup di **satu tempat** dan memberinya **nama**.

```
Tanpa fungsi                    Dengan fungsi
+-----------------+            +-----------------+
| aturan di A     |            | hitung_status() |
| aturan di B     |            +--------+--------+
| aturan di C     |                     |
+-----------------+            A -------+------- C
     ubah 3 tempat                 ubah 1 tempat
```

Fungsi juga punya **kontrak**: input apa masuk, output apa keluar. Pemanggil tidak perlu tahu isinya.

```
  argument        +----------------+        return
  80      ----->  |  hitung_status |  ----> "lulus"
                  +----------------+
                   (isi disembunyikan)
```

---

## 2. Referensi sintaks

```python
def nama_fungsi(parameter1, parameter2=default):
    """Docstring: kontrak fungsi."""
    hasil = parameter1 + parameter2
    return hasil

nilai = nama_fungsi(10, 5)
```

| Bagian | Arti |
|---|---|
| `def` | mendefinisikan fungsi, sekaligus **mengikat nama** ke object function |
| parameter | nama input di definisi |
| argument | nilai yang dikirim saat memanggil |
| `=default` | nilai yang dipakai kalau argument tidak diberikan |
| `return` | mengirim nilai balik dan **menghentikan** fungsi |
| tanpa `return` | fungsi mengembalikan `None` |
| `"""..."""` | docstring, tersimpan di `fungsi.__doc__` |
| `fungsi(...)` | memanggil (call) |

Docstring vs komentar:

| | Docstring | Komentar `#` |
|---|---|---|
| Dibaca program lain | ya (`help()`) | tidak |
| Isi | kontrak: input, output, izin mutasi | alasan teknis baris tertentu |

---

## 3. Contoh beranotasi

### Contoh 1: fungsi murni (pure)

```python
def hitung_status(nilai, batas=60):
    """Kembalikan status kelulusan. None berarti belum dinilai."""
    if nilai is None:
        return "belum dinilai"
    if nilai >= batas:
        return "lulus"
    return "tidak lulus"

print(hitung_status(80))
print(hitung_status(None))
print(hitung_status(65, 70))
```

- Setelah `return`, fungsi berhenti. Karena itu `elif` tidak perlu.
- Gaya ini disebut **early return**. Dia menghapus kebutuhan variabel flag.
- Fungsi ini **tidak mencetak apa pun**. Dia mengembalikan nilai.

### Contoh 2: `print` vs `return`

```python
def versi_print(nilai):
    print("lulus" if nilai >= 60 else "tidak lulus")

def versi_return(nilai):
    return "lulus" if nilai >= 60 else "tidak lulus"

versi_print(80)              # mencetak, hasilnya None
x = versi_return(80)         # x berisi "lulus"
print(x + "!")               # bisa diolah lagi
```

| | `print` | `return` |
|---|---|---|
| Tujuan | tampil di terminal | kirim nilai ke pemanggil |
| Bisa diolah lagi | tidak | ya |
| Bisa diuji otomatis | sulit | mudah |
| Nilai fungsi | `None` | yang kamu tentukan |

Aturan praktis: fungsi logika **return**, pencetakan dilakukan pemanggil.

### Contoh 3: argument menunjuk object yang sama

```python
def tambah_item(keranjang, item):
    keranjang.append(item)

def tambah_item_aman(keranjang, item):
    return keranjang + [item]
```

```
luar:  daftar ----+
                  v
              [ "apel" ]
                  ^
                  |
dalam: keranjang -+
```

- `tambah_item` memutasi object milik pemanggil. Ini **side effect**.
- `tambah_item_aman` membuat list baru dan mengembalikannya. Input tidak tersentuh.
- Keduanya sah. Yang berbahaya adalah memilih tanpa sadar. Kalau memutasi, sebut di docstring.

### Contoh 4: jebakan default mutable

```python
def catat(nama, riwayat=[]):
    riwayat.append(nama)
    return riwayat

print(catat("Berd"))   # ['Berd']
print(catat("Sari"))   # ['Berd', 'Sari']  <- bocor
```

```
def catat(...) dieksekusi sekali
        |
        v
  function object
  +--------------------+
  | __defaults__ = [ ] |  <-- satu list, dipakai semua panggilan
  +--------------------+
```

Perbaikan: pakai sentinel `None`, buat object baru di dalam fungsi.

```python
def catat(nama, riwayat=None):
    if riwayat is None:
        riwayat = []
    riwayat.append(nama)
    return riwayat
```

---

## 4. `any`, `all`, dan generator expression

Ini dipakai saat kamu perlu bertanya "apakah ada satu?" atau "apakah semua?" tanpa menulis loop penuh.

```python
siswa = [("Berd", 80), ("Tono", None)]

ada_nilai = any(nilai is not None for _, nilai in siswa)
semua_lulus = all(nilai is not None and nilai >= 60 for _, nilai in siswa)
```

| Bagian | Arti |
|---|---|
| `(expr for x in data)` | generator expression: hasilkan nilai satu per satu, tidak membuat list |
| `any(...)` | `True` jika ada satu yang truthy, berhenti saat menemukannya |
| `all(...)` | `False` jika ada satu yang falsy, berhenti saat menemukannya |
| `_` | konvensi untuk nilai yang tidak dipakai |

```
data: [None, 80, 55]
         |     |
         v     v
any(): cek None -> False, lanjut
       cek 80   -> True, BERHENTI  (item 55 tidak diperiksa)
```

Karena berhenti lebih awal, `any`/`all` lebih murah daripada loop penuh pada data besar.

Catatan: ini bukan pengganti semua loop. Pakai saat pertanyaannya memang "ada satu?" atau "semua?".

---

## 5. Scope dan call stack

### Urutan pencarian nama (LEGB)

| Huruf | Arti |
|---|---|
| L | Local: di dalam fungsi ini |
| E | Enclosing: fungsi pembungkus |
| G | Global: level module |
| B | Built-in: `print`, `len`, `any` |

### Call stack

```
pemanggil
   |  panggil hitung_status(80)
   v
+-- frame hitung_status --+
| nilai = 80              |
| eksekusi bytecode       |
| return "lulus"          |
+-------------------------+
   |
   v
lanjut di pemanggil
```

Setiap pemanggilan membuat **frame** baru. Frame menyimpan variabel lokal. Saat `return`, frame dibuang. Traceback yang kamu baca saat error adalah foto tumpukan frame ini.

### `UnboundLocalError`

```python
x = 10
def f():
    print(x)
    x = 5      # karena ada assignment ini, x dianggap lokal untuk SELURUH fungsi
f()            # UnboundLocalError
```

Kalau sebuah nama di-assign di mana pun di dalam fungsi, Python menganggapnya lokal di seluruh fungsi. Ini bukan bug Python, ini aturan scope.

---

## 6. Jebakan umum

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| Default mutable | data bocor antar panggilan | default `None` + buat baru di dalam |
| Lupa `return` | hasil `None` | pastikan setiap jalur mengembalikan nilai |
| `print` di fungsi logika | tidak bisa diuji/diolah | kembalikan nilai |
| Memutasi argument tanpa bilang | data pemanggil berubah | dokumentasikan atau kembalikan salinan |
| Nama parameter menutupi nama penting | `siswa`, `list`, `input` tertutup | ganti nama parameter |
| Fungsi melakukan banyak hal | sulit diberi nama | pecah jadi fungsi kecil |
| Bergantung pada variabel global | hasil sulit diprediksi | lewatkan sebagai parameter |
| Duplikasi aturan di dua fungsi | satu berubah, satu tidak | satu fungsi memanggil yang lain |

---

## 7. Biaya

- Pemanggilan fungsi punya overhead kecil. Tidak terasa di kode aplikasi, terasa di loop panas.
- Rekursi menambah frame; terlalu dalam menghasilkan `RecursionError`.
- Generator hemat memory karena tidak membuat list, tapi datanya hanya bisa dibaca sekali.
- Dua kali iterasi data (misal `ada_yang_dinilai` lalu `cari_gagal_pertama`) berarti dua pass. Untuk data kecil tidak masalah. Ukur kalau data besar.

## 8. Ringkasan

| Kebutuhan | Pilih | Alasan |
|---|---|---|
| Aturan dipakai berulang | fungsi | hidup di satu tempat, diberi nama |
| Kirim hasil ke pemanggil | `return` | bisa diolah dan diuji |
| Tampil ke terminal | `print` di pemanggil | fungsi logika tetap bisa dipakai ulang |
| Parameter opsional | default argument | dipakai kalau argument tidak dikirim |
| Default berupa list atau dict | `None` + buat di dalam | cegah state bocor antar panggilan |
| Cek ada satu yang memenuhi | `any(generator)` | short-circuit di temuan pertama |
| Cek semua harus memenuhi | `all(generator)` | short-circuit di kegagalan pertama |
| Cari nama yang bukan lokal | urutan LEGB | Local, Enclosing, Global, Built-in |
| Lacak error | call stack | traceback adalah foto frame saat error |
| Fungsi melakukan banyak hal | pecah jadi beberapa fungsi | lebih mudah diberi nama dan diuji |

Glossary singkat:

| Istilah | Arti |
|---|---|
| **Parameter** | Nama input di definisi fungsi |
| **Argument** | Nilai yang dikirim saat pemanggilan |
| **Docstring** | Teks kontrak fungsi, bisa dibaca lewat `help()` |
| **Pure function** | Tidak mengubah state luar, hasil hanya bergantung input |
| **Side effect** | Perubahan state di luar fungsi, misalnya memutasi argument |
| **Early return** | Keluar lebih awal supaya tidak perlu `elif` atau flag |
| **Frame** | Tempat variabel lokal untuk satu pemanggilan fungsi |
| **Generator expression** | Menghasilkan nilai satu per satu tanpa membuat list |
| **LEGB** | Urutan pencarian nama: Local, Enclosing, Global, Built-in |

Pemanggilan fungsi punya overhead kecil. Tidak terasa di kode aplikasi, terasa di loop panas.

---

---

## 9. Latihan (opsional)

1. Refactor `nilai.py` dari Topik 1.3 menjadi fungsi: `hitung_status`, `cari_gagal_pertama`, `ringkas`. Tanpa `print` di dalam fungsi logika.
2. Uji empat kasus batas dalam satu kali jalan.
3. Buktikan jebakan default mutable dengan `id()`, lalu perbaiki.

Contoh kode di atas tetap wajib diketik dan dijalankan. Latihan besar ini tidak wajib.

---

## 10. Checklist

- [ ] Bisa menjelaskan beda parameter dan argument.
- [ ] Bisa menjelaskan beda `print` dan `return`.
- [ ] Bisa menjelaskan kenapa `def f(x, daftar=[])` berbahaya.
- [ ] Bisa menjelaskan kenapa fungsi yang memutasi argument mengubah data pemanggil.
- [ ] Bisa membaca traceback sebagai call stack.

---

## 11. Referensi resmi

- <https://docs.python.org/3/tutorial/controlflow.html#defining-functions>
- <https://docs.python.org/3/reference/executionmodel.html>
- <https://docs.python.org/3/library/functions.html#any>
- <https://docs.python.org/3/glossary.html#term-generator>

---

**Navigasi:** [<< Previous: 1.3 Control flow](../1.3-kontrol-alur/README.md) | [Daftar isi](../../README.md) | [Next: 1.5 Struktur data >>](../1.5-struktur-data/README.md)
