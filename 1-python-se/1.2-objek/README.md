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

- `int& r = a;` → `r` adalah alias untuk `a`; menulis `r = 9` mengubah `a`.
- `int* p = &a;` → `p` menyimpan alamat `a`; `*p = 9` mengubah `a`.
- `const int&` → alias read-only, dipakai untuk melewatkan objek besar ke fungsi tanpa menyalin (padanan "reference murah" ala Python).

Jadi: **Python hampir semua hal adalah reference**, sementara **C++ default-nya value**. Itu perbedaan filosofis terbesar antara keduanya, dan sumber banyak kebingungan saat pindah dari Python ke C++.


