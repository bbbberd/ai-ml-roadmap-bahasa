# Topik 2: Di mana sebenarnya nilainya? Names, objects, references, dan mutability

> **Prasyarat:** Topik 1 (apa yang terjadi saat program Python dijalankan).
> **Kode latihan:** [`alias.py`](./alias.py) · **Catatan pribadi:** [`catatan.md`](./catatan.md)

**Tujuan topik ini:** setelah selesai, kamu bisa menjawab dengan yakin — "kalau saya menulis `b = a`, apakah `a` dan `b` menunjuk data yang sama?" — dan tahu kapan jawabannya menyebabkan bug.

---

## Konsepnya (dari nol)

Waktu Topik 1 saya bilang "variabel itu seperti kotak berlabel". Di Python, itu **menyesatkan**. Analogi itu benar untuk C++, tapi salah untuk Python.

> **Analogi yang lebih akurat:** bayangkan gudang besar berisi banyak **objek** (barang). Setiap objek menempati ruang dan punya nomor alamat. **Nama variabel** bukan kotak — nama itu **label kertas** yang kamu tempelkan ke sebuah objek. Kamu bisa menempel banyak label di satu objek, dan bisa memindahkan label ke objek lain.

Istilah yang perlu dipegang:

| Istilah | Arti |
|---|---|
| **Object** | Entitas di memory yang punya **type**, **nilai**, dan **alamat** (identity). |
| **Name** | Label di kodemu (`nama`, `umur`) yang menunjuk ke satu object. |
| **Namespace** | Tempat nama-nama hidup: kira-kira kamus "nama → object". Ada namespace global (level module) dan lokal (di dalam fungsi). |
| **Reference** | Acuan/penunjuk ke object. Nama menyimpan *reference*, bukan barangnya. |
| **Assignment** (`=`) | **Mengikat ulang** nama ke object. Tidak menyalin isi object. |
| **Aliasing** | Dua nama atau lebih menunjuk object yang **sama**. |
| **Mutability** | Kemampuan isi object diubah di tempat (*in place*). |
| **Immutable** | Isi object tidak bisa diubah. Operasi yang "mengubah" sebenarnya **membuat object baru**. Contoh: `int`, `float`, `str`, `tuple`, `bool`, `None`. |
| **Mutable** | Isi object bisa diubah di tempat. Contoh: `list`, `dict`, `set`. |

---

## Kenapa desainnya begini? Masalah apa yang dipecahkan?

Bayangkan assignment **menyalin** isi. Kalau kamu punya list 10 juta angka (±80 MB) lalu menulis `b = a`, Python harus menyalin 80 MB setiap kali. Itu lambat, boros memory, dan hampir selalu tidak kamu butuhkan.

Dengan model **reference**, `b = a` hanya menyalin satu alamat (biasanya 8 byte). Murah. Model ini juga membuat fungsi bisa menerima data besar tanpa menyalinnya — krusial untuk AI/ML, di mana array, tensor, dan model weights bisa berukuran gigabyte.

Harganya: kalau dua nama menunjuk object yang sama dan satu **mengubah** object itu, perubahan terlihat dari nama lain. Ini sumber bug yang sangat umum — dan alasan topik ini diajarkan sekarang.

---

## Cara kerjanya di bawah hood

### Struktur object di CPython

Setiap object Python diawali header berisi:

1. **Reference count** — berapa banyak nama/reference yang menunjuk object ini.
2. **Pointer ke type** — object ini bertipe apa.

Setelah header, baru datanya.

### `a = [1, 2, 3]`

1. Python membuat object list baru di **heap** — area memory untuk data yang hidupnya tidak terikat urutan pemanggilan fungsi. (Lawannya **stack**, dibahas di C++ nanti.)
2. Nama `a` di namespace diikat ke object itu. Reference count = 1.
3. **Yang disimpan di `a` hanyalah alamat object**, bukan isi list-nya.

### `b = a`

1. Python **tidak** menyalin list. Dia mengambil alamat yang ada di `a`, lalu mengikat `b` ke alamat yang sama.
2. Reference count naik jadi 2. Sekarang ada **aliasing**: `a` dan `b` menunjuk object yang identik.

### Kapan memory dibebaskan

Saat reference count turun ke 0 (semua nama dilepas atau di-rebind), CPython langsung membebaskan memory object itu. Ini **reference counting**.

Ada mekanisme tambahan, **garbage collector**, untuk object yang saling menunjuk membentuk lingkaran (*cycle*) sehingga refcount-nya tidak pernah nol.

### Alat untuk melihat ini

| Alat | Fungsi |
|---|---|
| `id(x)` | Identity object — praktis alamatnya. Dua nama dengan `id` sama = object yang sama. |
| `type(x)` | Tipe object. |
| `x is y` | **Identitas**: apakah menunjuk object yang sama? |
| `x == y` | **Kesamaan nilai**: apakah isinya sama? |

**`is` vs `==`:** dua list `[1, 2]` dan `[1, 2]` adalah dua object berbeda yang isinya sama → `==` bernilai `True`, `is` bernilai `False`.

- Salah: `if x is 0`
- Benar: `if x == 0`
- Pengecualian: `if x is None` adalah idiom yang **benar**, karena `None` hanya ada satu object.

### Jebakan: integer caching

CPython menyimpan cache untuk integer kecil (kira-kira −5 sampai 256). Jadi `a = 256; b = 256; a is b` bisa `True`, tapi untuk `257` bisa `False`.

Ini **detail implementasi**, bukan jaminan bahasa. Jangan pernah menulis logika yang bergantung pada ini. Kalau ragu, cek dokumentasi resmi versi Python yang kamu pakai.

### Immutable vs mutable: bagaimana "mengubah" bekerja

| Operasi | Immutable (`str`, `int`, `tuple`) | Mutable (`list`, `dict`) |
|---|---|---|
| `x = x + y` | membuat object **baru** | membuat object **baru** |
| `x += y` | membuat object **baru** | **mengubah in place** (list: seperti `extend`) |
| Efek ke alias | alias tidak berubah | alias **ikut berubah** |

Kenapa `+=` berbeda? Karena `+=` mencoba memanggil method **`__iadd__`** (dunder method — method khusus yang dipanggil Python saat kamu memakai operator).

- `list` punya `__iadd__` → mutate in place.
- `str`, `tuple`, `int` tidak punya → Python jatuh ke `__add__` → membuat object baru, lalu rebind.

**Aturan satu baris:** `+=` mencoba mutate; kalau tipenya tidak mendukung, dia membuat object baru dan rebind.

### Shallow copy vs deep copy

- `b = a.copy()` atau `b = list(a)` → **shallow copy**: struktur terluar baru, tapi **isi**-nya masih menunjuk object yang sama.
  - Kalau isinya immutable (`int`, `str`), aman.
  - Kalau isinya list lagi, masih teraliasing.
- `copy.deepcopy(a)` → **deep copy**: menyalin rekursif seluruh isi. Mahal, tapi benar-benar terpisah.

### Perbandingan dengan C++

Di C++, variabel **memang kotak**:

```cpp
int a = 5;   // 4 byte disediakan untuk a, nilai 5 disalin ke dalamnya
int b = a;   // b adalah kotak lain; nilai 5 DISALIN
b = 7;       // a tetap 5
```

Ini **value semantics**. C++ juga punya mekanisme "label":

| C++ | Arti |
|---|---|
| `int& r = a;` | `r` adalah **alias** untuk `a`. `r = 9` mengubah `a`. |
| `int* p = &a;` | `p` menyimpan **alamat** `a`. `*p = 9` mengubah `a`. |
| `const int&` | Alias read-only. Cara standar melewatkan objek besar ke fungsi tanpa menyalin dan tanpa mengizinkan mutasi. |

**Kesimpulan:** Python hampir semua hal adalah **reference**, sedangkan C++ default-nya **value**. Ini perbedaan filosofis terbesar antara keduanya, dan sumber banyak kebingungan saat pindah dari Python ke C++.

---

## Contoh konkret

### Contoh 1: aliasing dan mutasi

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)      # [1, 2, 3, 4]
```

- **Baris 1:** object list dibuat di heap; nama `a` diikat ke sana. refcount = 1.
- **Baris 2:** `b` diikat ke **object yang sama**. Tidak ada list baru. refcount = 2.
- **Baris 3:** `append` **mengubah list in place**. Karena `a` dan `b` menunjuk object yang sama, list itu sekarang `[1, 2, 3, 4]`.
- **Baris 4:** `a` menunjuk object yang sama → tercetak `[1, 2, 3, 4]`.

Bandingkan dengan versi yang benar-benar menyalin:

```python
a = [1, 2, 3]
b = a.copy()
b.append(4)
print(a)      # [1, 2, 3]
```

- **Baris 2:** `.copy()` membuat **object list baru** (shallow).
- **Baris 3:** `append` mengubah list **baru** milik `b`.
- **Baris 4:** `a` tidak tersentuh.

Tapi ingat: shallow copy tidak menyelamatkan struktur bersarang.

```python
m = [[1], [2]]
n = m.copy()
n[0].append(99)
print(m)      # [[1, 99], [2]]
```

- **Baris 1:** satu list luar berisi dua object list dalam.
- **Baris 2:** list **luar** disalin; isinya masih menunjuk dua list dalam yang sama.
- **Baris 3:** `n[0]` dan `m[0]` adalah object yang sama → `append` terlihat di `m`.
- **Baris 4:** hasil `[[1, 99], [2]]`.

### Contoh 2: immutable → rebinding, bukan mutasi

```python
s = "ab"
t = s
s = s + "c"
print(s, t)   # abc ab
```

- **Baris 1:** object `str "ab"` dibuat; `s` menunjuk ke sana.
- **Baris 2:** `t` menunjuk object yang sama. refcount = 2.
- **Baris 3:** `s + "c"` **membuat object str baru** `"abc"`. Lalu `s` **di-rebind** ke object baru itu. Object `"ab"` refcount turun ke 1 (masih dipegang `t`).
- **Baris 4:** `abc ab` — `s` dan `t` sekarang menunjuk object berbeda.

Poin kunci: **assignment tidak pernah mengubah object lama. Dia memindahkan label.**

### Contoh 3: `+=` yang menipu (paling penting)

```python
lst = [1]
alias = lst
lst += [2]
print(alias)  # [1, 2]
```

- **Baris 3:** untuk `list`, `+=` memanggil `__iadd__` → **mutate in place**. Object yang sama berubah jadi `[1, 2]`.
- **Baris 4:** `alias` menunjuk object yang sama → `[1, 2]`.

Sekarang ganti satu karakter:

```python
lst = [1]
alias = lst
lst = lst + [2]
print(alias)  # [1]
```

- **Baris 3:** `lst + [2]` **membuat list baru**, lalu `lst` di-rebind ke list baru itu. List lama tidak berubah.
- **Baris 4:** `alias` masih menunjuk list lama → `[1]`.

Dua versi ini terlihat hampir identik, tapi hasilnya berbeda. **Inilah kenapa kamu harus tahu kapan operasi membuat object baru dan kapan mengubah di tempat.**

### Contoh 4: bukti tidak terlihat ≠ tidak terjadi

```python
lst = [1]
alias = lst
lst += [2]
del alias        # alias dilepas
lst += [3]
print(lst)       # [1, 2, 3]
```

Mutasi tetap terjadi pada object yang sama, walaupun tidak ada "saksi" lain yang menunjuknya. **Tidak terlihat efeknya bukan berarti tidak ada mutasi.** Ini penting saat membaca kode orang lain: kamu harus melacak *siapa saja* menunjuk sebuah object.

---

## Mini-topik: `dict`

`dict` (dictionary) adalah kumpulan pasangan **key → value**. Analogi: kamus — kamu mencari berdasarkan **kata** (key), bukan urutan halaman.

```python
mahasiswa = {"nama": "Berd", "kota": "Jogja", "umur": 28}
```

- **Key** harus **hashable** — praktisnya immutable (`str`, `int`, `tuple`). Tidak bisa `list`.
- **Value** bisa apa saja: string, angka, list, bahkan dict lain.

**Kenapa ada:** untuk data yang diakses berdasarkan *label*, bukan posisi. List harus dicari satu per satu; dict bisa langsung menuju key-nya. Secara kasar, waktu aksesnya **tidak tumbuh** seiring jumlah data (istilah formal nanti: O(1)) karena di balik layar dict adalah **hash table**.

### Operasi dasar

| Kebutuhan | Cara |
|---|---|
| Baca nilai | `d["nama"]` — key tidak ada → `KeyError` |
| Baca aman | `d.get("nama", default)` — tidak error |
| Tambah/ubah | `d["baru"] = 1` |
| Cek key | `"nama" in d` (mengecek **key**, bukan value) |
| Hapus | `del d["nama"]` |
| Gabung (mutate) | `d.update(lain)` |
| Gabung (mutate, Python ≥3.9) | `d \|= lain` |
| Gabung (object baru, Python ≥3.9) | `d \| lain` |
| Iterasi | `for k in d` (key) · `d.items()` (key + value) |

Perhatikan polanya, sama seperti `+=` vs `+`:

- `update()` dan `\|=` → **memutasi**.
- `\|` → **membuat object baru**.
- `+=` **tidak ada** untuk dict → `TypeError: unsupported operand type(s) for +=: 'dict' and 'dict'`.

> `|` untuk dict butuh Python ≥3.9. Cek dengan `python3 --version`; kalau lebih lama, pakai `update()`.

---

## Implikasi praktis

### Kapan ini menggigit (bug nyata)

1. **Fungsi yang memutasi argumennya.** Di Python tidak ada "pass by value". Kalau kamu mengirim list ke fungsi dan fungsi itu `append`/`sort`/mengubah elemen, **caller ikut kena**.
   - Aturan praktis: fungsi sebaiknya tidak memutasi input kecuali namanya/janji-nya jelas. Perhatikan pola penamaan Python: `sort` (mutate) vs `sorted` (baru).
2. **Default argument mutable** — `def f(x, hasil=[])`. Bug klasik; dibahas tuntas di topik functions. Untuk sekarang: **jangan pakai list/dict sebagai default**.
3. **Shared config/state.** Dua bagian program memegang "config yang sama"; satu mengubahnya, yang lain rusak tanpa sebab jelas.
4. **Konkurensi.** Dua thread memutasi object yang sama tanpa sinkronisasi = **race condition** (hasil bergantung timing). Dibahas di Phase 8–9.

### Cara mengevaluasi / debug

- Curiga aliasing? Cetak `id(a)` dan `id(b)`. Sama = object yang sama.
- `is` hanya untuk identitas (`None`, sentinel object). `==` untuk nilai.
- Saat membuat fungsi, tentukan kontraknya: *bolehkah fungsi ini memutasi input?* Tulis di docstring. Ini kebiasaan engineer yang baik, bukan formalitas.
- Butuh isolasi? `copy()` untuk struktur dangkal, `copy.deepcopy()` kalau bersarang.

### Biaya (relevan ke minat performance)

| Aspek | Konsekuensi |
|---|---|
| **Memory** | Reference murah (±8 byte), tapi object tetap butuh memory. 1 juta `int` Python bukan 4 MB seperti C++ — tiap `int` adalah object penuh dengan header. Ini sebabnya NumPy ada: menyimpan angka dalam blok memory kontinu tanpa header per elemen. (Phase 3.) |
| **Waktu** | Shallow copy O(n) terhadap jumlah elemen; deepcopy jauh lebih mahal (rekursif + lookup). Mutate in place menghindari alokasi, tapi memicu aliasing bug. |
| **GC pressure** | Banyak membuat object baru (`s = s + x` di loop) → banyak alokasi + dealokasi → lebih lambat, memory lebih terfragmentasi. Ini alasan nyata `"".join(list)` lebih cepat daripada `+=` berulang di loop. |

### Pemetaan ke C++ (Tahap B nanti)

- Python name ≈ `PyObject*` (pointer), dengan aturan immutable/mutable.
- `T&` dan `T*` adalah cara eksplisit mendapatkan "label" semantics.
- `const T&` = melewatkan objek besar tanpa menyalin dan tanpa mengizinkan mutasi.
- `std::move` / move semantics = jawaban C++ untuk masalah yang sama: menghindari penyalinan mahal.

---

## Rangkuman dan glossary

**Tiga baris yang harus dihafal paham:**

1. `=` **memindahkan label** (rebind), tidak menyalin isi.
2. `+=` **mungkin mengubah isi object**; kalau tipenya tidak mendukung, dia membuat object baru.
3. `+` **selalu membuat object baru**.

**Tabel keputusan cepat:**

| Kamu ingin... | Pakai |
|---|---|
| Nama kedua untuk data yang sama | `b = a` (hati-hati aliasing) |
| Salinan independen, struktur datar | `b = a.copy()` |
| Salinan independen, struktur bersarang | `copy.deepcopy(a)` |
| Mengubah list di tempat | `a.append(x)`, `a += [x]`, `a.sort()` |
| Mendapat list baru tanpa mengubah asli | `a + [x]`, `sorted(a)`, `list(a)` |

**Istilah:** object · name · namespace · reference · aliasing · mutability · immutable · mutable · heap · stack · reference counting · garbage collector · dunder method (`__iadd__`, `__add__`) · shallow copy · deep copy · hashable · hash table.

---

## Latihan

**Tujuan:** membuktikan sendiri (bukan percaya kata saya) kapan aliasing menggigit, dan kapan `.copy()` tidak menyelamatkan.

**File:** [`alias.py`](./alias.py)

**Aturan:** tulis prediksimu di `catatan.md` **sebelum** menjalankan tiap langkah. Ini yang membedakan "eksperimen" dari "coba-coba sampai jalan".

**Langkah:**

1. Buat list `keranjang` berisi 2 string. Buat nama kedua yang menunjuk list itu. Cetak `id()` keduanya. Prediksi: apakah id-nya sama?
2. Tambahkan satu item lewat nama kedua. Prediksi: apa isi `keranjang`?
3. Buat salinan lewat `.copy()`, tambahkan item ke salinan. Prediksi: apa isi keduanya?
4. Buat list bersarang, salin dengan `.copy()`, ubah **isi list dalam** lewat salinan. Prediksi: apakah list asli ikut berubah?
5. Uji `+=` vs `+` pada list yang punya alias. **Penting:** alias harus dibuat tanpa `.copy()` di antaranya, dan jangan pakai ulang nama dari langkah sebelumnya. Kalau tidak, tesnya tidak menguji apa pun.
6. Buat `dict`, coba `+=`, catat error persisnya. Lalu uji `update()`, `|=`, dan `|` — buktikan mana yang memutasi dan mana yang membuat object baru (pakai `id()` dan tangkap hasil `|` ke nama baru).

**Hint:**

- `id()` mengembalikan angka besar; yang penting hanya apakah dua angka itu **sama atau beda**.
- Langkah 4: kamu mengubah object yang **di dalam**, bukan mengganti elemen luarnya. Itu kunci shallow copy.
- Langkah 5: tes yang tidak bisa gagal bukan tes. Kalau hasilnya sama saja mau kode benar atau salah, desainnya salah.
- Langkah 6: error-nya akan menyebut `unsupported operand type(s)`; baca baik-baik.
- Jangan pakai AI untuk menulis kode ini. Kalau macet, minta hint level berikutnya.

### Checklist pemahaman (self-check, bukan kuis)

- [ ] Bisa menjelaskan bedanya `is` dan `==` dengan contoh.
- [ ] Bisa menjelaskan kenapa `lst += [2]` dan `lst = lst + [2]` berbeda hasilnya.
- [ ] Bisa menjelaskan kenapa `.copy()` tidak menolong pada list bersarang.
- [ ] Bisa menyebutkan kapan dict memutasi dan kapan membuat object baru.
- [ ] Bisa menjelaskan kenapa C++ `int b = a` berbeda dari Python `b = a`.

---

## Referensi resmi (untuk English thread)

- Data model Python: <https://docs.python.org/3/reference/datamodel.html>
- Struktur data & `dict`: <https://docs.python.org/3/tutorial/datastructures.html>
- Modul `copy` (shallow vs deep): <https://docs.python.org/3/library/copy.html>
- Built-in function `id()`: <https://docs.python.org/3/library/functions.html#id>
