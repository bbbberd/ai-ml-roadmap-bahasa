# Topik 1.5: Struktur data

**Navigasi:** [<< Previous: 1.4 Functions](../1.4-fungsi/README.md) | [Daftar isi](../../README.md) | [Next: 1.6 Error handling >>](../1.6-error-handling/README.md)

**Tujuan:** memilih struktur data yang tepat dan tahu biayanya.

**Prasyarat:** Topik 1.1 sampai 1.4.
**Catatan dan eksperimen:** [`catatan.md`](./catatan.md)

Topik ini punya tiga bagian:

| Bagian | Isi | Pertanyaan utama |
|---|---|---|
| 1.5a | `list` | bagaimana menyimpan urutan yang berubah? |
| 1.5b | `tuple`, `set` | kapan data harus tetap, kapan harus unik? |
| 1.5c | `dict` lanjutan | bagaimana menyimpan data berdasarkan label? |

---

## 1. Kapan pakai apa

| Kebutuhan | Pilih | Alasan |
|---|---|---|
| Urutan, berubah, boleh duplikat | `list` | index, slice, method lengkap |
| Urutan, tetap, boleh duplikat | `tuple` | immutable, hashable, bisa jadi key |
| Unik, cek keanggotaan cepat | `set` | hash table, O(1) rata-rata |
| Akses lewat label | `dict` | key -> value, O(1) rata-rata |
| Urutan sekaligus label | `dict` | insertion order |
| Data dua dimensi | list berisi list | index ganda |

```
butuh urutan?
├── tidak, butuh unik dan cek cepat -> set
└── ya
    ├── isi berubah -> list
    ├── isi tetap -> tuple
    └── akses lewat nama -> dict
```

Kalau ragu, mulai dari `list`. Ganti hanya kalau butuh sifat khusus.

---

## 2. List (1.5a)

### Kenapa list ada

List menyimpan banyak nilai dalam satu urutan, bisa diakses lewat posisi, dan ukurannya bisa berubah. Tanpa list, kamu butuh satu variabel per item.

```
a = ["Berd", "Sari", "Tono"]
       index 0    1       2

a --> +--------+--------+--------+
      | ptr    | ptr    | ptr    |
      +---+----+---+----+---+----+
          v        v        v
       "Berd"   "Sari"   "Tono"
```

List menyimpan **reference** ke object, bukan object-nya langsung. Sifatnya **ordered** (punya urutan), **mutable** (bisa diubah), boleh duplikat, boleh campur tipe.

### Sintaks list

| Kebutuhan | Cara | Catatan |
|---|---|---|
| Kosong | `a = []` atau `a = list()` | |
| Berisi | `a = [1, 2, 3]` | |
| Isi berulang | `[0] * 5` | aman untuk nilai immutable |
| Akses | `a[0]`, `a[-1]` | index mulai 0, `-1` terakhir |
| Slice | `a[1:3]` | index 1 dan 2, batas akhir eksklusif |
| Salin dangkal | `a[:]`, `a.copy()` | list baru, isi tetap reference |
| Panjang | `len(a)` | O(1) |
| Cek isi | `x in a` | O(n) |
| Tambah satu | `a.append(x)` | di akhir |
| Tambah banyak | `a.extend(iterable)` | tiap elemen masuk |
| Sisip | `a.insert(i, x)` | menggeser elemen setelahnya |
| Ambil dan hapus | `a.pop()`, `a.pop(i)` | default terakhir |
| Hapus nilai | `a.remove(x)` | kemunculan pertama |
| Hapus posisi | `del a[i]` | |
| Urutkan di tempat | `a.sort()` | mengembalikan `None` |
| Urutkan salinan | `sorted(a)` | list baru |
| Balik urutan | `a.reverse()` | di tempat |

### Di bawah hood

CPython list adalah **dynamic array of pointers**: deretan alamat object di satu blok memory.

```
+--------+--------+--------+--------+--------+
| ptr 0  | ptr 1  | ptr 2  | kosong | kosong |   <- kapasitas > isi
+--------+--------+--------+--------+--------+
    |        |        |
    v        v        v
 object   object   object
```

- Blok sengaja dilebihkan (**over-allocation**), supaya `append` tidak memindahkan seluruh data tiap kali.
- `append` menaruh pointer di slot kosong berikutnya. Biayanya **amortized O(1)**: rata-rata konstan, walau sesekali ada realokasi.
- `insert(0, x)` dan `pop(0)` menggeser semua elemen. O(n).

```
insert(0, "x"):
sebelum: [A][B][C][_]
sesudah: [x][A][B][C]
             semua bergeser satu slot
```

- `x in a` memeriksa satu per satu. O(n).
- Slice membuat list **baru** dengan reference yang sama. Ini **shallow copy**.

### Contoh list

```python
buah = ["apel", "jeruk"]
buah.append("mangga")
buah.insert(1, "pisang")
print(buah)      # ['apel', 'pisang', 'jeruk', 'mangga']
print(buah[-1])  # 'mangga'
print(len(buah)) # 4
```

```python
a = [1, 2, 3, 4]
b = a            # alias
c = a[1:3]       # list baru
b.append(5)
c.append(99)
print(a)         # [1, 2, 3, 4, 5]
print(c)         # [2, 3, 99]
```

```python
nilai = [70, 90, 60]
urut = sorted(nilai)
nilai.sort(reverse=True)
print(nilai)     # [90, 70, 60]
print(urut)      # [60, 70, 90]
```

`sort()` mengubah di tempat dan mengembalikan `None`. `sorted()` membuat list baru.

```python
a = [1, 2]
a.append([3, 4])   # [1, 2, [3, 4]]
b = [1, 2]
b.extend([3, 4])   # [1, 2, 3, 4]
```

`append` memasukkan satu item, walaupun item itu list. `extend` memasukkan setiap elemen.

```python
grid = [[0] * 3] * 2
grid[0][0] = 1
print(grid)   # [[1, 0, 0], [1, 0, 0]]
```

```
grid --> [ ptr0, ptr0 ]
             |
             v
          [0, 0, 0]     satu list dalam, dipakai dua kali
```

Perbaikan tanpa comprehension, pakai loop:

```python
grid = []
for _ in range(2):
    grid.append([0] * 3)
grid[0][0] = 1
print(grid)   # [[1, 0, 0], [0, 0, 0]]
```

`[0] * 3` aman karena `0` immutable. `[[0] * 3] * 2` berbahaya karena yang diulang adalah reference.

### Biaya list

| Operasi | Biaya | Sebab |
|---|---|---|
| `a[i]` | O(1) | alamat slot dihitung langsung |
| `len(a)` | O(1) | panjang disimpan |
| `append(x)` | O(1) amortized | taruh di slot kosong |
| `pop()` | O(1) | ambil elemen terakhir |
| `insert(i, x)` | O(n) | geser elemen setelah `i` |
| `pop(0)`, `del a[0]` | O(n) | geser semua elemen |
| `x in a` | O(n) | cek satu per satu |
| `a.index(x)` | O(n) | cek satu per satu |
| `a[1:3]` | O(k) | salin k elemen |
| `a + b` | O(n + m) | list baru |
| `a.sort()` | O(n log n) | sorting |

Jangan `insert(0, x)` berulang di loop besar. Kalau butuh tambah di depan terus, pertimbangkan `collections.deque` nanti.

### Jebakan list

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| `b = a` dikira salinan | perubahan `b` terlihat di `a` | `b = a.copy()` atau `b = a[:]` |
| `[[0] * 3] * 2` | semua baris ikut berubah | buat tiap baris dengan loop |
| `x = a.sort()` | `x` berisi `None` | `a.sort()` lalu pakai `a`, atau `sorted(a)` |
| `append([...])` dikira `extend` | list bersarang tak terduga | `extend` untuk menambah banyak |
| `remove(x)` saat `x` tidak ada | `ValueError` | cek `x in a` dulu |
| `a[10]` saat panjang 3 | `IndexError` | cek `len(a)` |
| hapus item saat loop | ada item terlewat | loop dari salinan, atau buat list baru |

---

## 3. Tuple (1.5b)

### Kenapa tuple ada

Tuple seperti list, tapi **immutable** dan ukurannya tetap. Dipakai saat data tidak boleh berubah: koordinat, pasangan `(nama, nilai)`, atau hasil function yang mengembalikan beberapa nilai.

```
t = ("Berd", 80)
       index 0   1

t --> +--------+--------+
      | ptr    | ptr    |
      +---+----+---+----+
          v        v
       "Berd"     80
```

Slot pointer tidak bisa diganti. Ini yang membuat tuple bisa menjadi **dict key**, selama seluruh isinya hashable.

### Sintaks tuple

| Kebutuhan | Cara | Catatan |
|---|---|---|
| Kosong | `()` | |
| Satu elemen | `(5,)` | koma wajib, `(5)` itu int |
| Banyak | `(1, 2)` atau `1, 2` | kurung opsional |
| Dari iterable | `tuple([1, 2])` | |
| Akses | `t[0]`, `t[-1]` | seperti list |
| Slice | `t[1:3]` | hasil tuple baru |
| Panjang | `len(t)` | O(1) |
| Cek isi | `x in t` | O(n) |
| Hitung | `t.count(x)` | O(n) |
| Posisi | `t.index(x)` | O(n), `ValueError` kalau tidak ada |
| Unpack | `nama, nilai = t` | jumlah harus cocok |
| Tukar | `a, b = b, a` | tanpa variabel bantu |
| Gabung | `t1 + t2` | tuple baru |
| Ulang | `t * 3` | tuple baru |
| Ubah elemen | `t[0] = x` | `TypeError` |

### Contoh tuple

```python
siswa = ("Berd", 80)
nama, nilai = siswa
print(nama, nilai)   # Berd 80

a, b = 1, 2
a, b = b, a
print(a, b)          # 2 1

satu = (5,)
bukan = (5)
print(type(satu), type(bukan))  # <class 'tuple'> <class 'int'>
```

```python
t = (1, 2, 3)
# t[0] = 9   # TypeError

u = ([1, 2], "x")
u[0].append(3)
print(u)     # ([1, 2, 3], 'x')
```

Slot tuple tidak bisa diganti, tapi object mutable di dalamnya tetap bisa berubah. Immutable di level tuple, bukan deep.

```python
jarak = {("Jogja", "Solo"): 60}
print(jarak[("Jogja", "Solo")])   # 60

# jarak[["Jogja", "Solo"]] = 60
# TypeError: unhashable type: 'list'
```

### Biaya tuple

| Operasi | Biaya | Sebab |
|---|---|---|
| `t[i]` | O(1) | alamat slot dihitung langsung |
| `len(t)` | O(1) | panjang disimpan |
| `x in t` | O(n) | cek berurutan |
| `t[1:3]` | O(k) | salin k elemen |
| `t1 + t2` | O(n + m) | tuple baru |

Tuple biasanya lebih kecil dari list karena tidak punya ruang cadangan. Jangan mengoptimalkan mikro ini tanpa ukur.

### Jebakan tuple

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| `(5)` dikira tuple | `type` menunjukkan `int` | `(5,)` |
| `t[0] = x` | `TypeError` | buat tuple baru |
| tuple berisi list | isi ikut berubah | jangan anggap deep immutable |
| unpack jumlah tidak cocok | `ValueError` | samakan jumlah nama dan elemen |
| list sebagai dict key | `unhashable type` | pakai tuple |

---

## 4. Set (1.5b)

### Kenapa set ada

Set adalah kumpulan nilai **tanpa urutan** dan **tanpa duplikat**. Pertanyaan utamanya: "apakah x ada di sini?" dan "apa irisan atau gabungan dua kumpulan?".

```
list:  [10, 20, 30]   cek 30 -> lihat 10, lalu 20, lalu 30   O(n)
set:   {10, 20, 30}   cek 30 -> hash(30), langsung ke slot   O(1) rata-rata
```

### Sintaks set

| Kebutuhan | Cara | Catatan |
|---|---|---|
| Kosong | `set()` | `{}` itu dict kosong |
| Berisi | `{1, 2, 3}` | |
| Dari iterable | `set([1, 2, 2])` | hasil `{1, 2}` |
| Tambah | `s.add(x)` | O(1) rata-rata |
| Hapus, error kalau tidak ada | `s.remove(x)` | `KeyError` |
| Hapus, aman | `s.discard(x)` | tidak error |
| Ambil sembarang | `s.pop()` | `KeyError` kalau kosong |
| Cek isi | `x in s` | O(1) rata-rata |
| Union | `a \| b` | semua elemen |
| Intersection | `a & b` | elemen bersama |
| Difference | `a - b` | ada di `a`, tidak di `b` |
| Symmetric difference | `a ^ b` | ada di salah satu, tidak di keduanya |
| Mutate | `a \|= b`, `a &= b`, `a -= b`, `a ^= b` | mengubah `a` |
| Subset | `a <= b` | |
| Immutable | `frozenset(...)` | bisa jadi dict key |

Set tidak punya index dan tidak punya urutan, jadi `s[0]` adalah `TypeError`.

### Contoh set

```python
nilai = [80, 90, 80, 70, 90]
unik = set(nilai)
print(unik)          # {80, 90, 70}, urutan bisa berbeda
print(90 in unik)    # True
print(len(nilai), len(unik))   # 5 3
```

```python
a = {1, 2, 3}
b = {3, 4}
print(a | b)   # {1, 2, 3, 4}
print(a & b)   # {3}
print(a - b)   # {1, 2}
print(a ^ b)   # {1, 2, 4}
```

```
union          1 2 3 4
intersection       3
difference a-b 1 2
```

### Di bawah hood: hash table

Set dan dict memakai **hash table**. Untuk set:

```
nilai   hash(nilai)   slot
"apel"  0x9f3a...  ->  3   [3] -> "apel"
"jeruk" 0x1c88...  ->  7   [7] -> "jeruk"
```

1. `hash(nilai)` menghasilkan angka.
2. Angka menentukan slot.
3. Kalau slot terisi nilai lain, terjadi **collision**. Hash table menanganinya dengan probing.
4. Saat tabel terlalu penuh (**load factor** = jumlah entry dibagi jumlah bucket), tabel diperbesar dan semua nilai di-hash ulang. Ini O(n), tapi jarang, sehingga insert tetap O(1) rata-rata.

**Hashable** artinya nilainya bisa diubah jadi angka hash dan tidak berubah selama hidup. `int`, `str`, `tuple` (kalau isinya hashable) hashable. `list`, `dict`, `set` tidak.

Urutan set tidak dijamin. Untuk `str`, Python mengacak hash antar proses, jadi urutan bisa berbeda di run berikutnya. Jangan menulis logika yang bergantung pada urutan set.

### Biaya set

| Operasi | Biaya | Sebab |
|---|---|---|
| `x in s` | O(1) rata-rata | hash langsung ke slot |
| `s.add(x)` | O(1) rata-rata | hash lalu taruh |
| `s.remove(x)` | O(1) rata-rata | hash lalu hapus |
| `a \| b` | O(n + m) | gabungkan semua |
| `a & b` | O(n + m) | cek tiap elemen |
| `a - b` | O(n + m) | cek tiap elemen |
| `sorted(s)` | O(n log n) | sorting |

Worst case O(n) saat banyak collision, jarang untuk tipe bawaan.

### Jebakan set

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| `{}` dikira set kosong | itu `dict` | `set()` |
| `s[0]` | `TypeError` | set tidak ber-index |
| list dimasukkan ke set | `unhashable type` | pakai tuple |
| mengandalkan urutan | hasil print berubah | jangan bergantung urutan |
| ubah set saat loop | `RuntimeError` | loop `for x in list(s)` |
| `remove` nilai yang tidak ada | `KeyError` | `discard` |

---

## 5. Dict lanjutan (1.5c)

### Kenapa dict lanjutan

Di 1.2 kamu memakai dict untuk satu object. Sekarang skalanya naik: banyak object, nested, menghitung, mengelompokkan, dan tahu biayanya. Dict ada di mana-mana: JSON, config, response API, hasil query.

```
d = {"nama": "Berd", "nilai": 90}

key       hash          slot
"nama"  -> 0x9f3a... -> [0] -> "Berd"
"nilai" -> 0x1c88... -> [1] -> 90
```

### Sintaks dict

| Kebutuhan | Cara | Catatan |
|---|---|---|
| Kosong | `{}` atau `dict()` | |
| Literal | `{"a": 1, "b": 2}` | |
| Dari pasangan | `dict([("a", 1), ("b", 2)])` | |
| Dari keyword | `dict(a=1, b=2)` | key harus string |
| Dari keys | `dict.fromkeys(["a", "b"], 0)` | hati-hati value mutable |
| Baca | `d[k]` | `KeyError` kalau tidak ada |
| Baca aman | `d.get(k)`, `d.get(k, default)` | tidak error |
| Ambil atau set default | `d.setdefault(k, default)` | set kalau belum ada |
| Tulis | `d[k] = v` | menambah atau menimpa |
| Hapus | `del d[k]` | `KeyError` kalau tidak ada |
| Pop | `d.pop(k)`, `d.pop(k, default)` | |
| Pop terakhir | `d.popitem()` | pasangan terakhir (3.7+) |
| Cek key | `k in d` | mengecek key, bukan value |
| Panjang | `len(d)` | O(1) |
| Keys | `d.keys()` | view, bukan list |
| Values | `d.values()` | view |
| Items | `d.items()` | view pasangan `(key, value)` |
| Iterasi | `for k in d`, `for k, v in d.items()` | |
| Gabung, mutate | `d.update(other)`, `d \|= other` | mengubah `d` |
| Gabung, object baru | `d \| other` | dict baru, 3.9+ |
| Salin dangkal | `d.copy()` | isi tetap reference |
| Kosongkan | `d.clear()` | |

### Di bawah hood

Dict adalah hash table yang menyimpan pasangan key dan value.

```
entry:
+----------+----------+----------+
| hash key | key      | value    |
+----------+----------+----------+
```

- **Key harus hashable**, sama seperti elemen set. `str`, `int`, `tuple` boleh, `list` tidak.
- **Urutan adalah insertion order**, bukan sorted. Sejak Python 3.7 urutan ini dijamin.
- **`keys()`, `values()`, `items()` adalah view**, bukan salinan. View ikut berubah saat dict berubah. Untuk snapshot, bungkus dengan `list()`.
- `k in d` mengecek key, bukan value. Untuk value, `v in d.values()` dengan biaya O(n).

### Contoh dict

```python
d = {"nama": "Berd"}
print(d.get("nama"))       # Berd
print(d.get("umur"))       # None
print(d.get("umur", 0))    # 0
# d["umur"]                # KeyError
```

```python
kata = ["apel", "jeruk", "apel", "mangga", "apel"]
hitung = {}
for k in kata:
    hitung[k] = hitung.get(k, 0) + 1
print(hitung)   # {'apel': 3, 'jeruk': 1, 'mangga': 1}
```

`get(k, 0)` memberi 0 kalau key belum ada. Total O(n) rata-rata.

```python
data = [("Berd", "A"), ("Sari", "B"), ("Tono", "A")]
grup = {}
for nama, kelas in data:
    grup.setdefault(kelas, []).append(nama)
print(grup)   # {'A': ['Berd', 'Tono'], 'B': ['Sari']}
```

```
iterasi 1: setdefault("A", []) -> buat list -> append("Berd")
iterasi 2: setdefault("B", []) -> buat list -> append("Sari")
iterasi 3: setdefault("A", []) -> list yang SAMA -> append("Tono")
```

```python
siswa = {
    "Berd": {"nilai": 90, "kota": "Jogja"},
    "Sari": {"nilai": 80, "kota": "Solo"},
}
print(siswa["Berd"]["nilai"])   # 90
siswa["Berd"]["nilai"] = 95
print(siswa["Berd"])            # {'nilai': 95, 'kota': 'Jogja'}
```

```python
d = {"a": 1}
ks = d.keys()
print(list(ks))   # ['a']
d["b"] = 2
print(list(ks))   # ['a', 'b']
```

`ks` adalah view. `list(ks)` adalah snapshot.

```python
d = dict.fromkeys(["a", "b"], [])
d["a"].append(1)
print(d)   # {'a': [1], 'b': [1]}
```

```
d --> "a" -> list A
      "b" -> list A     (object yang sama)
```

Perbaikan, buat object baru per key:

```python
d = {}
for k in ["a", "b"]:
    d[k] = []
d["a"].append(1)
print(d)   # {'a': [1], 'b': []}
```

```python
a = {"x": 1, "y": 2}
b = {"y": 99, "z": 3}

c = a | b      # dict baru
print(c)       # {'x': 1, 'y': 99, 'z': 3}, key kanan menang
print(a)       # {'x': 1, 'y': 2}

a |= b         # mutasi a
print(a)       # {'x': 1, 'y': 99, 'z': 3}
```

### Biaya dict

| Operasi | Biaya | Sebab |
|---|---|---|
| `d[k]` | O(1) rata-rata | hash langsung ke slot |
| `d[k] = v` | O(1) rata-rata | hash lalu tulis |
| `k in d` | O(1) rata-rata | cek key lewat hash |
| `del d[k]` | O(1) rata-rata | hash lalu hapus |
| `len(d)` | O(1) | panjang disimpan |
| iterasi | O(n) | semua entry |
| `d.copy()` | O(n) | salin semua entry |
| `d \| other` | O(n + m) | gabung dua dict |
| `d.update(other)` | O(m) | masukkan m entry |
| `sorted(d)` | O(n log n) | sorting key |
| `v in d.values()` | O(n) | values bukan hash table |

Memory: setiap entry menyimpan hash, pointer key, dan pointer value. Dict cepat, tapi lebih boros memory daripada list untuk data yang sebenarnya berurutan.

### Jebakan dict

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| `d["x"]` key tidak ada | `KeyError` | `.get` atau cek `in` |
| `get` mengembalikan `None` | tidak bisa bedakan "tidak ada" dan value `None` | cek `in`, atau pakai sentinel |
| `fromkeys` dengan value mutable | semua key berbagi object | loop, buat baru per key |
| `copy()` pada nested | dict dalam masih shared | `copy.deepcopy` |
| ubah dict saat loop | `RuntimeError` | loop `list(d.items())` |
| `keys()` dikira list | tidak bisa index | `list(d.keys())` |
| andalkan urutan sorted | urutan insertion | `sorted(d)` |
| list sebagai key | `unhashable type` | pakai tuple |
| `x in d` dikira cek value | mengecek key | `x in d.values()`, O(n) |
| `pop` key tidak ada | `KeyError` | `pop(k, default)` |

---

## 6. Ringkasan

| Operasi | `list` | `tuple` | `set` | `dict` |
|---|---|---|---|---|
| Akses index | O(1) | O(1) | tidak ada | tidak ada |
| Cek `in` | O(n) | O(n) | O(1) rata-rata | O(1) rata-rata, key |
| Tambah | `append` O(1) amortized | tidak bisa | `add` O(1) rata-rata | `d[k]=v` O(1) rata-rata |
| Hapus | `pop()` O(1), `pop(0)` O(n) | tidak bisa | `remove` O(1) rata-rata | `del` O(1) rata-rata |
| Urut | `sort` O(n log n) | tidak bisa | `sorted` O(n log n) | `sorted` O(n log n) |
| Duplikat | boleh | boleh | tidak | key unik |

Glossary singkat:

| Istilah | Arti |
|---|---|
| **Ordered** | Punya urutan yang bisa diandalkan |
| **Mutable** | Isi bisa diubah di tempat |
| **Immutable** | Isi tidak bisa diubah, operasi membuat object baru |
| **Hashable** | Bisa diubah jadi angka hash dan tidak berubah |
| **Hash table** | Struktur yang memetakan key ke slot lewat hash |
| **Collision** | Dua nilai jatuh ke slot yang sama |
| **Load factor** | Rasio jumlah entry terhadap jumlah bucket |
| **View** | Jendela dinamis ke isi dict, bukan salinan |
| **Shallow copy** | Struktur luar baru, isi tetap reference yang sama |
| **Amortized O(1)** | Rata-rata konstan dalam jangka panjang |
| **O(1)** | Kerja tidak tumbuh seiring jumlah data |
| **O(n)** | Kerja tumbuh sebanding jumlah data |

---

## 7. Latihan (opsional)

Semua latihan bersifat opsional, tanpa deadline, tanpa gating. Contoh kode di atas tetap wajib diketik dan dijalankan.

**List:**

1. Buat list 5 angka. Cetak `a[0]`, `a[-1]`, `a[1:4]`, `len(a)`.
2. Buktikan `b = a` vs `b = a[:]` dengan `id()` dan mutasi.
3. Buktikan `[[0] * 3] * 2` bocor, lalu perbaiki dengan loop.
4. Urutkan dengan `sort()` dan `sorted()`, tunjukkan mana yang mengembalikan list baru.

**Tuple dan set:**

5. Buat tuple `(nama, nilai)`, unpack, lalu tukar isi dua variabel tanpa variabel bantu.
6. Buktikan `(5)` dan `(5,)` beda tipe dengan `type()`.
7. Buat list berisi duplikat, ubah ke set, bandingkan `len`.
8. Buat dua set, cetak union, intersection, difference, symmetric difference.
9. Buktikan tuple bisa jadi dict key dan list tidak.
10. Buktikan tuple berisi list masih bisa berubah isinya.

**Dict:**

11. Hitung frekuensi kata dari list 10 kata.
12. Kelompokkan daftar `(nama, kelas)` dengan `setdefault`.
13. Buat nested dict 3 siswa, ubah satu nilai dalam.
14. Buktikan `fromkeys` bocor, lalu perbaiki dengan loop.
15. Buktikan `|` vs `|=` dengan `id()`.
16. Buktikan view berubah setelah dict dimutasi, bandingkan dengan `list(...)`.

---

## 8. Checklist

- [ ] Bisa memilih `list`, `tuple`, `set`, atau `dict` untuk kasus sederhana.
- [ ] Bisa menjelaskan `b = a` vs `b = a[:]`.
- [ ] Bisa menjelaskan `(5)` vs `(5,)`.
- [ ] Bisa menjelaskan kenapa `x in set` O(1) dan `x in list` O(n).
- [ ] Bisa menjelaskan `|` vs `|=`.
- [ ] Bisa menjelaskan kenapa `fromkeys` dengan list bocor.
- [ ] Bisa menjelaskan kenapa `[[0] * 3] * 2` bocor.

---

## 9. Referensi resmi

- Struktur data: <https://docs.python.org/3/tutorial/datastructures.html>
- List: <https://docs.python.org/3/library/stdtypes.html#lists>
- Tuple: <https://docs.python.org/3/library/stdtypes.html#tuples>
- Set dan frozenset: <https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset>
- Dict: <https://docs.python.org/3/library/stdtypes.html#mapping-types-dict>
- Time complexity: <https://wiki.python.org/moin/TimeComplexity>
- Hashable: <https://docs.python.org/3/glossary.html#term-hashable>

---

**Navigasi:** [<< Previous: 1.4 Functions](../1.4-fungsi/README.md) | [Daftar isi](../../README.md) | [Next: 1.6 Error handling >>](../1.6-error-handling/README.md)
