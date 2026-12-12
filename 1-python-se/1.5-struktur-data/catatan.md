# Catatan: 1.5 Struktur data

> Ditulis ulang oleh mentor dari log sesi. Silakan koreksi dan tambah sendiri.

---

## Yang dikerjakan

- 1.5a list: contoh dan operasi dasar di REPL.
- 1.5b tuple dan set: contoh, plus 6 latihan opsional.
- 1.5c dict lanjutan: contoh, plus 6 latihan opsional.
- Semua dijalankan di Python 3.13.5, sebagian besar lewat REPL.

## Temuan: `-0` bukan index dari belakang

Transkrip:

```python
>>> buah = ["apel", "jeruk"]
>>> buah.append("mangga")
>>> buah.insert(1, "pisang")
>>> print(buah)
['apel', 'pisang', 'jeruk', 'mangga']
>>> print(buah[-0])
apel
```

`-0` sama dengan `0`, jadi `buah[-0]` adalah `buah[0]`. Index negatif mulai dari `-1` untuk elemen terakhir.

```
index:   0      1       2       3
buah:  apel  pisang  jeruk  mangga
index:  -4    -3      -2     -1
```

`-len(buah)` adalah elemen pertama. Di luar rentang itu, `IndexError`.

---

## Eksperimen contoh 1.5a

```python
>>> buah = ["apel", "jeruk"]
>>> buah.append("mangga")
>>> buah.insert(1, "pisang")
>>> print(buah)
['apel', 'pisang', 'jeruk', 'mangga']
>>> print(buah[-1])
mangga
>>> print(buah[3])
mangga
>>> print(len(buah))
4
>>> print(buah[1])
pisang
>>> print(buah[0])
apel
>>> print(buah[-0])
apel
```

```python
>>> nilai = [70, 90, 60]
>>> urut = sorted(nilai)
>>> nilai.sort(reverse=True)
>>> print(nilai)
[90, 70, 60]
>>> print(urut)
[60, 70, 90]
```

```python
>>> a = [1, 2]
>>> a.append([3, 4])
>>> print(a)
[1, 2, [3, 4]]
>>> b = [1, 2]
>>> b.extend([3, 4])
>>> print(b)
[1, 2, 3, 4]
```

```python
>>> grid = [[0] * 3] * 2
>>> grid[0][0] = 1
>>> print(grid)
[[1, 0, 0], [1, 0, 0]]
>>> grid = []
>>> for _ in range(2):
...     grid.append([0] * 3)
...
>>> grid[0][0] = 1
>>> print(grid)
[[1, 0, 0], [0, 0, 0]]
```

---

## Jawaban opsional 1.5b: tuple dan set

```python
>>> siswa = ("Berd", 90)
>>> nama, nilai = siswa
>>> nama, nilai = nilai, nama
>>> print(nama, nilai)
90 Berd
```

```python
>>> lima = (5)
>>> lima_koma = (5,)
>>> print(type(lima), type(lima_koma))
<class 'int'> <class 'tuple'>
```

```python
>>> duplikat = [1, 1, 2]
>>> print(len(duplikat), len(set(duplikat)))
3 2
```

```python
>>> a = {1, 2, 3, 4}
>>> b = {3, 4, 5, 6}
>>> print(a | b)
{1, 2, 3, 4, 5, 6}
>>> print(a & b)
{3, 4}
>>> print(a - b)
{1, 2}
>>> print(a ^ b)
{1, 2, 5, 6}
```

```python
>>> d = {(1, 2): "OK"}
>>> print(d)
{(1, 2): 'OK'}
>>> try:
...     d[[1, 2]] = "Gagal"
... except TypeError as e:
...     print("Error:", e)
...
Error: unhashable type: 'list'
```

```python
>>> t = (1, [2])
>>> t[1].append(3)
>>> print(t)
(1, [2, 3])
```

---

## Jawaban opsional 1.5c: dict lanjutan

```python
>>> kata = ["apel", "jeruk", "apel", "mangga", "apel", "jeruk", "pisang",\
 "mangga", "apel", "kiwi"]
>>> freq = {}
>>> for k in kata:
...     freq[k] = freq.get(k, 0) + 1
...
>>> print(freq)
{'apel': 4, 'jeruk': 2, 'mangga': 2, 'pisang': 1, 'kiwi': 1}
```

```python
>>> data = [("Berd", "A"), ("Sari", "B"), ("Ayu", "A"), ("Budi", "B")]
>>> grup = {}
>>> for nama, kelas in data:
...     grup.setdefault(kelas, []).append(nama)
...
>>> print(grup)
{'A': ['Berd', 'Ayu'], 'B': ['Sari', 'Budi']}
```

```python
>>> siswa = {
...     "S1": {"nama": "Berd", "nilai": 80},
...     "S2": {"nama": "Sari", "nilai": 95},
...     "S3": {"nama": "Ayu", "nilai": 70}
... }
>>> siswa["S3"]["nilai"] = 85
>>> print(siswa)
{'S1': {'nama': 'Berd', 'nilai': 80}, 'S2': {'nama': 'Sari', 'nilai': 95}, 'S3': {'nama': 'Ayu', 'nilai': 85}}
```

```python
>>> bocor = dict.fromkeys("AB", [])
>>> bocor["A"].append(1)
>>> print("Bocor:", bocor)
Bocor: {'A': [1], 'B': [1]}
```

Percobaan perbaikan sempat salah ketik nama variabel, lalu keluar dengan `Ctrl+C`:

```python
>>> aman = {}
>>> for k in "AB": aman[k] = []
... aman["A"].append(a)
...
KeyboardInterrupt
```

`a` tidak terdefinisi. Setelah `Ctrl+C`, versi yang benar:

```python
>>> aman = {}
>>> for k in "AB":
...     aman[k] = []
...
>>> aman["A"].append(1)
>>> print("Aman:", aman)
Aman: {'A': [1], 'B': []}
```

```python
>>> d = {"a": 1}
>>> print(id(d))
138510551970816
>>> d = d | {"b": 2}
>>> print(id(d))
138510551959744
>>> d |= {"c": 3}
>>> print(id(d))
138510551959744
```

`|` membuat dict baru, `id` berubah. `|=` memutasi object yang sama, `id` tetap.

```python
>>> d = {"a": 1}
>>> v, l = d.keys(), list(d.keys())
>>> d["b"] = 2
>>> print("view:", v)
view: dict_keys(['a', 'b'])
>>> print("list:", l)
list: ['a']
```

`v` adalah view, ikut berubah. `l` adalah snapshot, tetap.

---

## Hasil latihan opsional

| Bagian | Hasil |
|---|---|
| 1.5b tuple dan set | 6 soal benar |
| 1.5c dict lanjutan | 6 soal benar, satu typo nama variabel diperbaiki |

---

## Error dan pelajaran

| Kejadian | Pelajaran |
|---|---|
| `print(buah[-0])` menghasilkan `apel` | `-0` sama dengan `0`, bukan index dari belakang |
| `(5)` bertipe `int` | koma yang membuat tuple, bukan kurung |
| `d[[1, 2]] = ...` | list tidak hashable, tuple bisa |
| `dict.fromkeys("AB", [])` bocor | value mutable dipakai bersama semua key |
| `d = d \| {"b": 2}` mengubah `id` | `\|` membuat object baru |
| `d \|= {"c": 3}` tidak mengubah `id` | `\|=` memutasi object yang sama |
| view berubah, `list(keys)` tidak | view vs snapshot |
| `aman["A"].append(a)` lalu `Ctrl+C` | typo nama variabel, bukan bug konsep |

---

## Yang sudah dipahami

- List mutable, tuple immutable, set unik, dict berbasis key.
- `b = a` adalah alias, `b = a[:]` adalah shallow copy.
- Slice membuat list baru, tetapi isinya tetap reference.
- `sort()` di tempat dan mengembalikan `None`, `sorted()` membuat list baru.
- `append` menambah satu item, `extend` menambah banyak.
- `[[0] * 3] * 2` mengulang reference, bukan membuat list baru.
- `(5,)` tuple, `(5)` int.
- Tuple bisa jadi dict key, list tidak.
- Set dan dict memakai hash table, cek keanggotaan O(1) rata-rata.
- `|` membuat object baru, `|=` memutasi.
- `keys()`, `values()`, `items()` adalah view.
- `fromkeys` dengan value mutable membuat semua key berbagi object.

## Pertanyaan terbuka

- Seberapa besar perbedaan memory tuple vs list pada data besar? (ukur di Phase 9)
- Bagaimana detail collision resolution CPython? (baca sumber, nanti)
- Kapan `dict` lebih boros memory daripada list berpasangan? (ukur)
- Kapan `frozenset` lebih tepat daripada `set`? (saat butuh hashable atau benar-benar beku)
- Apakah urutan `set` bisa diandalkan? (tidak)

## Berikutnya

Topik 1.6 Error handling: `try` / `except` / `else` / `finally`, jenis error, dan cara membaca traceback.
