# Topik 2: Di mana sebenarnya nilainya? Names, objects, references, dan mutability

## Konsepnya (dari nol)

Waktu topik pertama saya bilang "variabel itu seperti kotak berlabel". Di Python, itu ***menyesatkan***.

**Analogi yang lebih akurat:** bayangkan gudang besar berisi banyak **objek (barang)**. Setiap objek menempati ruang dan punya nomor alamat. **Nama variabel** bukan kotak nama itu **label kertas** yang kamu tempelkan ke sebuah objek. Kamu bisa menempel banyak label di satu objek. Kamu juga bisa melepas label dari satu objek dan menempelkannya ke objek lain.

Istilah yang perlu kamu pegang:

- **Object:** entitas di memory yang punya **type**, **nilai**, dan **alamat** (identity). Contoh: objek `int` bernilai `28`, objek `str` berisi `"Jogja"`, objek `list` berisi kumpulan acuan.
- **Name:** label di kodemu (`nama`, `umur`) yang menunjuk ke satu object. Nama disimpan di **namespace** — kira-kira kamus berisi pasangan "nama → object".
- **Namespace:** tempat nama-nama hidup. Ada namespace global (level module) dan lokal (di dalam fungsi). Nanti penting saat bahas scope.
- **Reference:** acuan/penunjuk ke object. Nama di Python menyimpan *reference*, bukan nilai barangnya.
- **Assignment** (`=`): **mengikat ulang** nama ke object. Tidak menyalin isi object.
- **Aliasing:** kondisi ketika dua nama atau lebih menunjuk ke object yang **sama**.
- **Mutability** (kemampuan berubah): object **mutable** isinya bisa diubah di tempat (in place), misal `list`, `dict`, `set`. Object **immutable** tidak bisa diubah, misal `int`, `float`, `str`, `tuple`, `bool`, `None`. "Tidak bisa diubah" artinya operasi yang terlihat seperti mengubah sebenarnya **membuat object baru**.

## Kenapa desainnya begini? Masalah apa yang dipecahkan?

Bayangkan assignment **menyalin** isi. Kalau kamu punya list berisi 10 juta angka (±80 MB) lalu menulis `b = a`, Python harus menyalin 80 MB setiap kali. Itu lambat, boros memory, dan sebagian besar waktu tidak kamu butuhkan. Dengan model **reference**, `b = a` hanya menyalin satu alamat (biasanya 8 byte). Murah.

Model ini juga membuat fungsi bisa menerima data besar tanpa menyalinnya, penting sekali untuk AI/ML, di mana data (array, tensor, model weights) bisa berukuran gigabyte.

Tapi seperti semua trade-off, ada harga: kalau dua nama menunjuk object yang sama dan satu di antaranya **mengubah** object itu, perubahan terlihat dari nama lain. Ini sumber bug yang sangat umum — dan alasan topik ini diajarkan sekarang, bukan nanti.

## Cara kerjanya di bawah hood

**Struktur sebuah object Python (CPython):** setiap object diawali header berisi (a) **reference count**, berapa banyak nama/reference yang menunjuk ke object ini, dan (b) penunjuk ke **type**-nya. Setelah header, baru datanya.

### Saat kamu menulis a = [1, 2, 3]:

1. Python membuat object list baru di memory (di area yang disebut **heap**, ruang memory untuk data yang hidupnya tidak terikat urutan pemanggilan fungsi; lawannya **stack**, nanti di C++).
2. Nama a di namespace diikat ke object itu. Reference count object = 1.
3. **Yang disimpan di `a` hanyalah alamat object**, bukan isi list-nya.

### Saat kamu menulis b = a:

1. Python **tidak** menyalin list. Dia mengambil alamat yang ada di `a`, lalu mengikat `b` ke alamat yang sama.
2. Reference count object itu naik jadi 2. Sekarang ada **aliasing**: `a` dan `b` menunjuk object yang identik.

**Saat reference count turun ke 0** (semua nama dilepas atau di-rebind), CPython langsung membebaskan memory object itu. Ini **reference counting**. Ada mekanisme tambahan (**garbage collector**) untuk menangani object yang saling menunjuk membentuk lingkaran (cycle) sehingga refcount-nya tidak pernah nol.

### Alat untuk melihat ini:

- `id(x)` → identity object, praktis alamatnya. Dua nama dengan `id` sama = object yang sama.
- `type(x)` → tipe object.
- `x is y` → **identitas**: apakah dua nama menunjuk object yang sama?
- `x == y` → **kesamaan nilai**: apakah isinya sama? (Bisa `True` walaupun object berbeda.)

**Perbedaan `is` vs `==`:** dua list `[1,2]` dan `[1,2]` adalah dua object berbeda yang isinya sama → `==` True, is False. Ini akan jadi bug nyata kalau kamu menulis `if x is 0` (salah) alih-alih `if x == 0`. Pengecualian: `if x is None` adalah idiom yang benar, karena `None` adalah satu object tunggal.

**Satu jebakan yang harus kamu tahu (dan jangan diandalkan):** CPython menyimpan cache untuk integer kecil (kira-kira −5 sampai 256). Jadi `a = 256; b = 256; a is b` bisa `True`. Tapi untuk `257` bisa `False`. Ini **detail implementasi**, bukan jaminan bahasa. Jangan pernah menulis logika yang bergantung pada ini. Kalau ragu, cek dokumentasi resmi versi Python yang kamu pakai.

### Immutable vs mutable — bagaimana "mengubah" bekerja:

| **Operasi** | **Object immutable (str, int, tuple)** | **Object mutable (list, dict)** |
| --- | --- | --- |
| `x = x + y` | membuat object **baru** | membuat object **baru** |
| `x += y` | membuat object **baru** (kecuali dioptimalkan) | **mengubah in place** (untuk list: seperti `extend`) |
| Efek ke alias | alias tidak berubah | alias **ikut berubah** |

Baris `x += y` adalah yang paling sering menipu orang: untuk `list` dia mutate; untuk `str` dia membuat baru. Ini bukan inkonsistensi acak `+=` memanggil method `__iadd__` kalau ada (list punya, str tidak), kalau tidak ada jatuh ke `__add__`. Kamu belum perlu tahu dunder method sekarang; cukup tahu **perilakunya berbeda per tipe**.

### Salinan dangkal vs dalam (shallow vs deep copy):

- `b = a.copy()` atau `b = list(a)` → **shallow copy**: list barunya baru, tapi **isi**-nya masih menunjuk object yang sama. Kalau isinya object immutable (`int`, `str`), aman. Kalau isinya list lagi, masih teraliasing.
- `copy.deepcopy(a)` → **deep copy**: menyalin rekursif seluruh isi. Mahal, tapi benar-benar terpisah.

### Perbandingan dengan C++ (penting untuk track kamu):

Di C++, variabel **memang kotak**:

```cpp
int a = 5;    // 4 byte disediakan untuk a, nilai 5 disalin ke dalamnya
int b = a;    // b adalah kotak lain; nilai 5 DISALIN
b = 7;        // a tetap 5
```

Ini **value semantics**. C++ juga punya reference/pointer untuk mendapatkan perilaku "label":

- `int& r = a;` → `r` adalah **alias** untuk `a`; menulis `r = 9` mengubah `a`.
- `int* p = &a;` → `p` menyimpan **alamat** `a`; `*p = 9` mengubah `a`.
- `const int&` → alias read-only, dipakai untuk melewatkan objek besar ke fungsi tanpa menyalin (padanan "reference murah" ala Python).

Jadi: **Python hampir semua hal adalah reference**, sementara **C++ default-nya value**. Itu perbedaan filosofis terbesar antara keduanya, dan sumber banyak kebingungan saat pindah dari Python ke C++.

## Contoh konkret

### Contoh 1: aliasing dan mutasi

```python
a = [1,2,3]
b = a
b.append(4)
print(a)
```

- **Baris 1:** object list `[1,2,3]` dibuat di heap. Nama `a` diikat ke object itu. refcount = 1.
- **Baris 2:** `b` diikat ke **object yang sama**. Tidak ada list baru. refcount = 2. Sekarang aliasing.
- **Baris 3:** `append` adalah method yang **mengubah list in place**. Karena `b` dan `a` menunjuk object yang sama, list itu sekarang `[1,2,3,4]`.
- **Baris 4:** `a` menunjuk object yang sama -> tercetak `[1,2,3,4]`.

Banyak pemula mengira `b = a` menyalin list. Tidak. Bandingkan dengan versi yang benar-benar menyalin:

```python
a = [1,2,3]
b = a.copy()
b.append(4)
print(a)
```

- **Baris 2:** `.copy()` membuat **object list baru** (shallow), isinya acuan ke object yang sama (disini `int`, jadi aman).
- **Baris 3:** `append` mengubah list **baru** milik `b`.
- **Baris 4:** `a` tidak tersentuh -> `[1,2,3]`.

Tapi ingat shallow copy:

```python
m = [[1], [2]]
n = m.copy()
n[0].append(99)
print(m)
```

- **Baris 1:** satu list luar berisi dua object list dalam.
- **Baris 2:** list luar disalin; isi-nya masih menunjuk dua list dalam yang sama.
- **Baris 3:** `n[0]` dan `m[0]` adalah object yang sama -> `append` terlihat di `m` juga.
- **Baris 4:** hasil `[[1, 99], [2]]`.

### Contoh 2: immutable: rebinding, bukan mutasi

```python
a = "ab"
t = s
s = s + "c"
print(s, t)
```

- **Baris 1:** object `str "ab"` dibuat, `s` menunjuk ke sana.
- **Baris 2:** `t` menunjuk object yang sama. refcount = 2.
- **Baris 3:** `s + "c"` **membuat object str baru** "abc". Lalu `s` **di-rebind** ke object baru itu. Object `"ab"` refcount turun jadi 1 (masih dipegang `t`).
- **Baris 4:** `abc ab` -> `s` dan `t` sekarang menunjuk object berbeda.

Point kuncinya: **assignment tidak pernah mengubah object lama. Dia memindahkan label.**

### Contoh 3: `+=` yang menipu (ini yang paling penting)

```python
lst = [1]
alias = lst
lst += [2]
print(alias)
```

- **Baris 3:** untuk `list`, `+=` memanggil `__iadd__` -> **mutate in place** (seperti `extend`). Object yang sama berubah jadi `[1,2]`.
- **Baris 4:** `alias` menunjuk object yang sama -> tecetak `[1,2]`.

sekarang ganti satu karakter:

```python
lst = [1]
alias = lst
lst = lst + [2]
print(alias)
```

- **Baris 3:** `lst + [2]` **membuat list baru** `[1,2]`, lalu `lst` di-rebind ke list baru itu. List lama tidak berubah.
- **Baris 4:** `alias` masih menunjuk list lama -> tecetak `[1]`

Dua versi ini terlihat hampir identik, tapi hasilnya berbeda. Inilah kenapa kamu harus tahu **kapan operasi membuat object baru dan kapan mengubah di tempat**.

## Implikasi praktis

**Kapan ini menggigit (bug nyata)**:

- **Fungsi yang memutasi argumennya.** Di python tidak ada "pass by value". Kalau kamu mengirim list ke fungsi dan fungsi itu `append`/`sort`/mengubah elemen, **caller ikut kena**. Ini sering tidak diinginkan. Aturan praktis: fungsi sebaiknya tidak memutasi input kecuali namanya/janji-nya jelas (misal `sort` vs `sorted` di Python justru dinamai untuk membedakannya, perhatikan pola penamaan itu).
- **Default argument yang mutable**  (`def f(x, hasil=[])`). Ini bug klasik, kita bahas tuntas di topik functions. Sekarang cukup tahu: **jangan pakai list/dict sebagai dfault**.
- **Shared config/state**. Dua bagian program memegang "config yang sama", satu mengubahnya, yang lain rusak tanpa sebab yang jelas.
- **Konkurensi**. Dua thread memutasi object yang sama tanpa sinkronisasi = **race condition** (hasil bergantung timing). Nanti di phase 8-9.

**Cara mengevaluasi/mendebug:**

- Kalau curiga aliasing: cetak `id(a)` dan `id(b)`. Sama = object yang sama.
- Gunakan `is` hanya untuk identitas (`None`, sentinel object), gunakan `==` untuk nilai.
- Saat membuat fungsil, tentukan kontraknya: *apakah fungsi ini boleh memutasi input?* Tulis di docstring-nya. Ini kebiasaan engineer ayng baik, bukan formalitas.
- Kalau butuh isolasi: `copy()` untuk struktur dangkal, copy.deepcopy() kalau bersarang.

**Biaya (relevan ke minat performance-mu)**

- **Memory:** reference murah (±8 byte), tapi object tetap butuh memory. 1 juta `int` python bukan **4 mb** seperti di C++, tiap `int` adalah objek penuh dengan header. Ini sebabnya NumPy ada: dia menyimpan angka dalam blok memory kontinu tanpa header per elemen. (Nanti di topik 3).
- **Waktu:** shallow copy O(n) terhadap jumlah elemen; deepcopy jauh lebih mahal (rekursif + lookup). Mutate in place menghindari alokasi, tapi memicu aliasing bug. Trade-off lagi.
- **GC pressure:** banyak membuat object baru (misal s = s + x di loop) menghasilkan banyak alokasi + dealokasi -> lebih lambat dan lebih banyak fragmentasi memory. Ini alasan nyata kenapa `"".join(list)` lebih cepat daripada `+=` berulang di loop.

**Pemetaan ke C++ (untuk Tahap B nanti):**

- Python name == `PyObject*` (pointer), tapi dengan aturan immutable/mutable.
- `T&` dan `T*` di C++ adalah cara eksplisit mendapatkan "label" semantics.
- `const T&` = cara standar melewatkan objek besar tanpa menyalin dan tanpa mengizinkan mutasi.
- `std::move` / move semantics (nanti) adalah jawaban C++ untuk masalah yang sama: menghindari penyalinan mahal.

## Latihan kecil untuk topik ini

### Tujuan:
membuktikan sendiri (bukan percaya kataku) kapan aliasing menggigit, dan kapan `.copy()` tidak menyelamatkan.

**File:** `alias.py di` folder phase-1.

**Aturan penting latihan ini: tulis prediksimu di catatan.md SEBELUM menjalankan tiap langkah.** Ini yang membedakan "eksperimen" dari "coba-coba sampai jalan".

### Langkah:

1. Buat list `keranjang` berisi 2 string. Buat nama kedua yang menunjuk list itu. Cetak `id()` keduanya (pakai fungsi `id()`). Prediksi: apakah id-nya sama?
2. Tambahkan satu item lewat nama kedua. Prediksi: apa isi `keranjang`?
3. Buat salinan lewat `.copy()`, tambahkan item ke salinan. Prediksi: apa isi keduanya sekarang?
4. Buat list bersarang (list di dalam list), salin dengan `.copy()`, ubah **isi list dalam** lewat salinan. Prediksi: apakah list asli ikut berubah? (Ini uji shallow copy.)
5. Tulis dua versi `+=` vs `+` pada list yang punya alias, seperti Contoh 3. Prediksi output masing-masing.
6. Coba `+=` pada sebuah `dict`. Catat error persisnya. Lalu cari di dokumentasi: operator/method apa yang benar untuk menggabungkan dict.

### Hint (bukan jawaban):

- `id()` mengembalikan angka besar; yang penting hanya apakah dua angka itu `sama atau beda`, bukan nilainya.
- Untuk langkah 4, perhatikan kata "isi list dalam" — kamu mengubah object yang di dalam, bukan mengganti elemen luarnya. Itu kunci shallow copy.
- Untuk langkah 6, error-nya akan memberitahu tipe apa yang tidak mendukung operasi itu; baca baik-baik.
- Jangan pakai AI untuk menulis kode ini. Kalau macet, minta hint level berikutnya.
