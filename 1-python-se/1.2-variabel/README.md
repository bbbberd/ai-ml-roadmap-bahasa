# Topik 1.2: Names, objects, references, dan mutability

**Navigasi:** [<< Previous: 1.1 Pendahuluan](../1.1-pendahuluan/README.md) | [Daftar isi](../../README.md) | [Next: 1.3 Control flow >>](../1.3-kontrol-alur/README.md)

**Tujuan:** bisa menjawab dengan yakin, "kalau saya menulis `b = a`, apakah `a` dan `b` menunjuk data yang sama?", dan tahu kapan jawabannya menyebabkan bug.

**Prasyarat:** Topik 1.1.
**Kode latihan:** [`alias.py`](./alias.py) · **Catatan:** [`catatan.md`](./catatan.md)

---

## 1. Kenapa ini ada

Kalau `b = a` menyalin isi, list 10 juta angka (sekitar 80 MB) harus disalin setiap assignment. Lambat dan boros. Python memilih **reference**: `b = a` hanya menyalin alamat (sekitar 8 byte).

```
SALIN ISI (bayangkan)            REFERENCE (yang Python pakai)

a: [........ 80 MB ........]     a: alamat 0x1f2a ---+
b: [........ 80 MB ........]                         v
                                 b: alamat 0x1f2a -> [ data ]
```

Harganya: dua nama bisa menunjuk object yang sama. Kalau satu mengubah isinya, yang lain ikut melihat perubahan. Itu sumber bug yang dipelajari di topik ini.

---

## 2. Model mental: nama adalah label

> Analogi 2 kalimat: bayangkan gudang berisi objek. Nama variabel adalah label kertas yang ditempel ke objek, bukan kotak yang menampung objek.

```
namespace (nama -> object)              heap (object)
+----------------------+                +------------------+
| a  ----------------> | ------------>  | [1, 2, 3]        |
| b  ----------------> | ------------>  | id sama          |
+----------------------+                +------------------+
```

`b = a` menempel label kedua ke object yang sama. Tidak ada data baru.

| Istilah | Arti |
|---|---|
| **Object** | Entitas di memory dengan type, nilai, dan alamat (identity) |
| **Name** | Label di kode (`a`, `umur`) yang menunjuk satu object |
| **Namespace** | Tempat nama hidup, kira-kira kamus "nama -> object" |
| **Reference** | Acuan ke object. Nama menyimpan reference, bukan barangnya |
| **Assignment** (`=`) | Mengikat ulang nama ke object. Tidak menyalin isi |
| **Aliasing** | Dua nama atau lebih menunjuk object yang sama |
| **Mutability** | Kemampuan isi object diubah di tempat (in place) |
| **Immutable** | Isi tidak bisa diubah. Operasi "mengubah" membuat object baru. Contoh: `int`, `float`, `str`, `tuple`, `bool`, `None` |
| **Mutable** | Isi bisa diubah di tempat. Contoh: `list`, `dict`, `set` |

---

## 3. Di bawah hood

Setiap object CPython diawali header:

```
+----------------------+----------------------+------------------+
| reference count      | pointer ke type      | data object      |
| (berapa yang pegang) | (int, list, ...)     | (isi sebenarnya) |
+----------------------+----------------------+------------------+
```

`a = [1, 2, 3]`:

1. List baru dibuat di **heap**: area memory untuk data yang hidupnya tidak terikat urutan pemanggilan fungsi. Lawannya **stack**, area untuk data lokal fungsi, dibahas di C++ nanti.
2. Nama `a` di namespace diikat ke object itu. Reference count = 1.
3. Yang disimpan di `a` hanya alamat.

`b = a`:

1. Tidak ada list baru. `b` diikat ke alamat yang sama.
2. Reference count = 2. Sekarang terjadi **aliasing**.

Saat reference count turun ke 0, CPython membebaskan memory. Ini **reference counting**. **Garbage collector** menangani object yang saling menunjuk membentuk lingkaran (`cycle`), sehingga refcount tidak pernah nol.

| Alat | Fungsi |
|---|---|
| `id(x)` | identity object, praktis alamatnya |
| `type(x)` | tipe object |
| `x is y` | identitas: object yang sama? |
| `x == y` | kesamaan nilai: isinya sama? |

```python
a = [1, 2]
b = [1, 2]
a == b   # True  (isi sama)
a is b   # False (dua object berbeda)
```

| Salah | Benar | Kenapa |
|---|---|---|
| `if x is 0` | `if x == 0` | `is` membandingkan identitas, bukan nilai |
| | `if x is None` | pengecualian: `None` hanya satu object |

**Jebakan integer caching:** CPython menyimpan cache integer kecil (sekitar -5 sampai 256). `a = 256; b = 256; a is b` bisa `True`, untuk `257` bisa `False`. Ini detail implementasi, jangan pernah diandalkan.

---

## 4. Mutability: `+=` vs `+`

| Operasi | Immutable (`str`, `int`, `tuple`) | Mutable (`list`, `dict`) |
|---|---|---|
| `x = x + y` | object baru | object baru |
| `x += y` | object baru, lalu rebind | **mutate in place** (list: seperti `extend`) |
| Efek ke alias | tidak berubah | **ikut berubah** |

Kenapa? `+=` mencoba memanggil method khusus **`__iadd__`**. **Dunder method** adalah method yang dipanggil Python saat kamu memakai operator.

- `list` punya `__iadd__`, jadi mutate in place.
- `str`, `tuple`, `int` tidak punya, jadi Python jatuh ke `__add__`: membuat object baru, lalu rebind.

```
MUTATE (list +=)                     REBIND (list = list +)

a --> [1, 2] <-- b                   awal:  a --> [1, 2] <-- b

setelah a += [3]:                    setelah a = a + [3]:
a --> [1, 2, 3] <-- b                a --> [1, 2, 3]   (object baru)
      ^                                   b --> [1, 2]  (object lama)
      object sama, isi berubah
```

```python
lst = [1]
alias = lst
lst += [2]
print(alias)   # [1, 2]
```

```python
lst = [1]
alias = lst
lst = lst + [2]
print(alias)   # [1]
```

Dua versi terlihat hampir sama, hasilnya berbeda. Satu karakter (`+=` vs `= ... +`) mengubah arti.

### Shallow copy vs deep copy

`b = a.copy()` atau `b = list(a)` adalah **shallow copy**: struktur luar baru, isi masih menunjuk object yang sama.

```
m (luar) --> [ ptr0, ptr1 ]
                |      |
                v      v
              [1]    [2]          <-- object dalam, dipakai bersama
                ^      ^
                |      |
n (luar) --> [ ptr0, ptr1 ]       <-- list luar baru (shallow)
```

```python
m = [[1], [2]]
n = m.copy()
n[0].append(99)
print(m)   # [[1, 99], [2]]
```

`copy.deepcopy(a)` adalah **deep copy**: menyalin rekursif seluruh isi. Mahal, tapi benar-benar terpisah.

```
DEEP COPY
m --> [ [1], [2] ]
n --> [ [1], [2] ]     semua object baru
```

---

## 5. Mini-topik: `dict`

`dict` adalah kumpulan pasangan **key -> value**. Akses berdasarkan label, bukan posisi.

```python
mahasiswa = {"nama": "Berd", "kota": "Jogja", "umur": 28}
```

```
           key        value
        +--------+  +---------+
        | "nama" |->| "Berd"  |
        | "kota" |->| "Jogja" |
        | "umur" |->| 28      |
        +--------+  +---------+
```

- **Key** harus **hashable**: nilainya bisa dihitung jadi angka hash dan tidak berubah. Praktisnya immutable (`str`, `int`, `tuple`). `list` tidak bisa.
- **Value** bisa apa saja.
- Di balik layar dict adalah **hash table**. Akses key kira-kira **O(1)**: waktunya tidak tumbuh seiring jumlah data.

| Kebutuhan | Cara |
|---|---|
| Baca nilai | `d["nama"]`, key tidak ada -> `KeyError` |
| Baca aman | `d.get("nama", default)` |
| Tambah/ubah | `d["baru"] = 1` |
| Cek key | `"nama" in d` (mengecek key, bukan value) |
| Hapus | `del d["nama"]` |
| Gabung, mutate | `d.update(lain)`, `d \|= lain` (Python 3.9+) |
| Gabung, object baru | `d \| lain` (Python 3.9+) |
| Iterasi | `for k in d`, `d.items()` untuk key + value |

Pola sama seperti `+=` vs `+`: `update()` dan `|=` memutasi, `|` membuat object baru. `+=` tidak ada untuk dict, hasilnya `TypeError`.

---

## 6. Jebakan nyata

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| Fungsi memutasi argument | caller ikut berubah | dokumentasikan, atau kembalikan salinan |
| Default argument mutable (`def f(x, hasil=[])`) | data bocor antar panggilan | default `None`, buat baru di dalam |
| Shared config/state | satu bagian rusak tanpa sebab jelas | salin sebelum mengubah |
| Race condition | dua thread mengubah object yang sama | sinkronisasi (Phase 8-9) |

Aturan praktis: perhatikan penamaan. `sort()` memutasi, `sorted()` membuat baru. Curiga aliasing? Cetak `id(a)` dan `id(b)`.

---

## 7. Biaya

| Aspek | Konsekuensi |
|---|---|
| **Memory** | Reference murah (sekitar 8 byte), tapi 1 juta `int` Python bukan 4 MB seperti C++ karena tiap `int` object penuh dengan header. Ini alasan NumPy ada (Phase 3) |
| **Waktu** | Shallow copy O(n). Deepcopy jauh lebih mahal. Mutate in place menghindari alokasi, tapi memicu bug aliasing |
| **GC pressure** | Banyak membuat object baru di loop berarti banyak alokasi dan dealokasi. Ini alasan `"".join(list)` lebih cepat daripada `+=` berulang |

---

## 8. Ringkasan

Tiga aturan:

1. `=` memindahkan label (rebind), tidak menyalin isi.
2. `+=` mungkin mengubah isi object; kalau tipe tidak mendukung, dia membuat object baru.
3. `+` selalu membuat object baru.

| Kamu ingin... | Pakai |
|---|---|
| Nama kedua untuk data yang sama | `b = a` (hati-hati aliasing) |
| Salinan independen, struktur datar | `b = a.copy()` |
| Salinan independen, struktur bersarang | `copy.deepcopy(a)` |
| Mengubah list di tempat | `a.append(x)`, `a += [x]`, `a.sort()` |
| List baru tanpa mengubah asli | `a + [x]`, `sorted(a)`, `list(a)` |

Istilah: object, name, namespace, reference, aliasing, mutability, immutable, mutable, heap, stack, reference counting, garbage collector, dunder method, shallow copy, deep copy, hashable, hash table.

---

## 9. Kontras dengan C++

Di C++, variabel memang kotak:

```cpp
int a = 5;   // 4 byte disiapkan untuk a, nilai 5 disalin ke dalamnya
int b = a;   // b kotak lain, nilai 5 DISALIN
b = 7;       // a tetap 5
```

| C++ | Arti |
|---|---|
| `int& r = a;` | `r` alias untuk `a` |
| `int* p = &a;` | `p` menyimpan alamat `a` |
| `const int&` | alias read-only, cara melewatkan objek besar tanpa menyalin |
| `std::move` | cara C++ menghindari penyalinan mahal |

Python default-nya reference, C++ default-nya value. Nama Python kira-kira setara `PyObject*` (pointer) dengan aturan immutable/mutable. Ini perbedaan filosofis terbesar dan sumber kebingungan saat pindah.

---

## 10. Latihan (opsional)

Tujuan: membuktikan sendiri kapan aliasing menggigit dan kapan `.copy()` tidak menolong.
File: [`alias.py`](./alias.py)

**Aturan:** tulis prediksi di [catatan.md](./catatan.md) sebelum menjalankan.

1. Buat list `keranjang` 2 string. Buat nama kedua. Cetak `id()` keduanya. Prediksi: sama?
2. Tambah item lewat nama kedua. Prediksi isi `keranjang`.
3. Salin dengan `.copy()`, tambah item ke salinan. Prediksi isi keduanya.
4. Buat list bersarang, salin dengan `.copy()`, ubah isi list dalam lewat salinan. Prediksi: asli ikut berubah?
5. Uji `+=` vs `+` pada list ber-alias. Alias harus dibuat langsung, tanpa `.copy()`.
6. Buat dict, coba `+=`, catat error. Lalu uji `update()`, `|=`, `|`, buktikan mana yang memutasi (pakai `id()`).

Hint: `id()` yang penting hanya sama atau beda. Langkah 4 mengubah object di dalam, bukan mengganti elemen luar. Tes yang tidak bisa gagal bukan tes. Jangan pakai AI, minta hint level berikutnya kalau macet.

---

## 11. Checklist

- [ ] Bisa menjelaskan beda `is` dan `==`.
- [ ] Bisa menjelaskan kenapa `lst += [2]` dan `lst = lst + [2]` berbeda.
- [ ] Bisa menjelaskan kenapa `.copy()` tidak menolong list bersarang.
- [ ] Bisa menyebut kapan dict memutasi dan kapan membuat object baru.
- [ ] Bisa menjelaskan kenapa C++ `int b = a` beda dari Python `b = a`.

---

## 12. Referensi resmi

- Data model: <https://docs.python.org/3/reference/datamodel.html>
- Struktur data dan dict: <https://docs.python.org/3/tutorial/datastructures.html>
- Modul copy: <https://docs.python.org/3/library/copy.html>
- `id()`: <https://docs.python.org/3/library/functions.html#id>

---

**Navigasi:** [<< Previous: 1.1 Pendahuluan](../1.1-pendahuluan/README.md) | [Daftar isi](../../README.md) | [Next: 1.3 Control flow >>](../1.3-kontrol-alur/README.md)
