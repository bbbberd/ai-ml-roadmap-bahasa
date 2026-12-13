# Catatan: 1.7 OOP

> Ditulis ulang oleh mentor dari log sesi. Silakan koreksi dan tambah sendiri.

---

## Yang dikerjakan

- 1.7a: tujuh contoh materi dan tujuh latihan class/object.
- 1.7b: tujuh contoh materi dan delapan latihan inheritance, composition, dunder.
- Latihan 1.7b digabung menjadi satu file `1.7b/latihan/latihan.py`.
- Tiga error dari review diperbaiki.
- `1.7a/latihan/dompet.py` dan `1.7b/latihan/latihan.py` memakai `SaldoTidakCukup(ValueError)`.
- Python 3.13.5.

---

## Struktur file

| Lokasi | Isi |
|---|---|
| `1.7a/siswa.py` | contoh class dasar, `__init__`, `status`, `__str__` |
| `1.7a/dompet.py` | contoh attribute dan method yang mengubah state |
| `1.7a/sma.py` | contoh class attribute vs instance attribute |
| `1.7a/kelas.py` | contoh class attribute mutable yang bocor |
| `1.7a/latihan/` | latihan class/object |
| `1.7b/praktik1.py` sampai `praktik7.py` | tujuh contoh 1.7b |
| `1.7b/latihan/latihan.py` | delapan latihan 1.7b digabung, memakai `if __name__ == "__main__":` |

---

## Praktik 1.7a

### Class dasar dan `__str__`

```python
a = Siswa("Berd", 90)
b = Siswa("Sari", 55)
print(a)
print(b)
```

```
Berd: lulus
Sari: tidak lulus
```

`Siswa` di `1.7a/siswa.py` punya `__init__`, `status(batas=60)`, dan `__str__`. Semua jalan.

### Attribute dan method

```python
d = Dompet(10000)
d.tambah(5000)
print(d.saldo)    # 15000
d.tarik(7000)
print(d.saldo)    # 8000
```

Method `tambah` dan `tarik` mengubah `self.saldo`. Ini contoh state object yang berubah.

### Class attribute vs instance attribute

```
SMA 1
SMA 1
SMA 2
SMA 1
SMA 1
```

Urutannya: `a.sekolah`, `b.sekolah`, lalu `a.sekolah`, `b.sekolah`, `Siswa.sekolah`.

`a.sekolah = "SMA 2"` membuat instance attribute baru. Class attribute `Siswa.sekolah` tetap `"SMA 1"`.

### Class attribute mutable

```python
class Kelas:
    siswa = []

    def tambah(self, nama):
        self.siswa.append(nama)

a = Kelas()
b = Kelas()
a.tambah("Berd")
print(b.siswa)
```

```
['Berd']
```

`a` dan `b` berbagi list yang sama. Ini kebocoran yang sama seperti default argument mutable di 1.4.

### `__str__` vs tanpa `__str__`

```python
class Polos:
    pass

class Rapi:
    def __str__(self):
        return "Ini objek Rapi"

print(Polos())
print(Rapi())
```

```
<__main__.Polos object at 0x...>
Ini objek Rapi
```

Tanpa `__str__`, `print` menampilkan alamat memory.

### Custom exception

Setelah revisi:

```python
class SaldoTidakCukup(ValueError):
    pass
```

```python
d = Dompet(100)
d.tambah(50)
try:
    d.tarik(200)
except SaldoTidakCukup as e:
    print("Gagal:", e)
```

```
Gagal: Kurang 50
```

`SaldoTidakCukup` sekarang turunan `ValueError`. Pemanggil bisa menangkap tipe spesifik, atau `ValueError` untuk semua validasi nilai.

### `isinstance` vs `type is`

```python
class Hewan: pass
class Kucing(Hewan): pass

k = Kucing()
print(isinstance(k, Kucing))  # True
print(isinstance(k, Hewan))   # True
print(type(k) is Kucing)      # True
print(type(k) is Hewan)       # False
```

`isinstance` mengenali subclass. `type is` hanya cocok untuk tipe persis.

### `__dict__`

```python
class Mobil:
    roda = 4

    def __init__(self, warna):
        self.warna = warna

m = Mobil("Merah")
print(m.__dict__)              # {'warna': 'Merah'}
print("roda" in Mobil.__dict__)  # True
```

```
Instance dict: {'warna': 'Merah'}
Class dict   : True
```

Instance attribute ada di `m.__dict__`. Class attribute ada di `Mobil.__dict__`.

---

## Praktik 1.7b

### Inheritance dan polymorphism

```python
hewan = [Anjing("Bobi"), Kucing("Mimi")]
for h in hewan:
    print(h)
```

```
Bobi: guk
Mimi: meong
```

`Anjing` dan `Kucing` mewarisi `__init__` dan `__str__`, lalu meng-override `bersuara`.

### `super().__init__` dan override

```python
s = SiswaBerprestasi("Berd", 90, True)
print(s.nama, s.nilai, s.beasiswa)
print(s.status())
```

```
Berd 90 True
lulus (beasiswa)
```

`super().__init__(nama, nilai)` mengisi field induk. `super().status()` memakai perilaku induk, lalu menambah informasi beasiswa.

### Composition

```python
m = Mobil("Avanza", Mesin(100))
print(m.nyalakan())
```

```
Avanza: mesin 100 hp menyala
```

`Mobil` memegang object `Mesin`, bukan mewarisinya.

### Duck typing

```python
def cetak_status(obj):
    print(obj.status())

cetak_status(Siswa("Berd", 90))
cetak_status(Robot())
```

```
lulus
aktif
```

Selama object punya `.status()`, fungsi bisa menerimanya.

### `__eq__` dan `__hash__`

```python
a = Siswa("Berd", 90)
b = Siswa("Berd", 90)
print(a == b)          # True
print(a is b)          # False
print(len({a, b}))     # 1
```

```
True
False
1
```

`==` membandingkan isi karena `__eq__`. `is` membandingkan identity. Set berisi satu object karena `__eq__` dan `__hash__` konsisten.

### `__len__` dan `__getitem__`

```python
t = Tim(["Berd", "Sari"])
print(len(t))
print(t[0])
print(t[-1])
```

```
2
Berd
Sari
```

`len(t)` memanggil `__len__`. `t[0]` dan `t[-1]` memanggil `__getitem__`.

### `__add__`

```python
print(Vektor(1, 2) + Vektor(3, 4))
```

```
(4, 6)
```

`+` memanggil `__add__` dan mengembalikan object `Vektor` baru.

### File latihan gabungan

`1.7b/latihan/latihan.py` menjalankan delapan latihan sekaligus:

```
--- 1. Polymorphism ---
Guk!
Meong!

--- 2. Inheritance & Override ---
Lulus (Prestasi: Olimpiade)

--- 3. Composition ---
Mobil bermesin Bensin
Mobil bermesin Listrik

--- 4. Duck Typing ---
Status: Lulus (Prestasi: Olimpiade)
Status: Online

--- 5. Set & Hash ---
Jumlah di set: 1

--- 6. Len & Getitem ---
3 | Sari

--- 7. Operator Overloading (+) ---
Vektor(6, 4)

--- 8. Custom Exception ---
Error: Saldo 50 kurang untuk tarik 100
```

File ini memakai `if __name__ == "__main__":`, jadi kode eksekusi tidak jalan saat file di-import. Ini pola yang benar.

---

## Perbaikan dari review

| Masalah | File | Sebab | Perbaikan | Status |
|---|---|---|---|---|
| Output bound method | `1.7b/praktik3.py` | `self.mesin.nyala` tidak dipanggil | tambah `()` di belakang `nyala` | beres |
| `NameError: Siswa` | `1.7b/praktik4.py` | class `Siswa` tidak ada di file itu | definisikan `Siswa` di file yang sama | beres |
| `NameError: sb` | latihan 4 | `sb` dibuat di file lain | gabung latihan ke satu file | beres |
| Custom exception terlalu umum | `1.7a/latihan/dompet.py`, `1.7b/latihan/latihan.py` | turunan `Exception` | turunkan dari `ValueError` | beres |
| File terpisah sulit dijalankan | `1.7b/latihan/` | tiap file punya namespace sendiri | gabung, tambah main guard | beres |

Kedua file sekarang konsisten memakai `SaldoTidakCukup(ValueError)`.

---

## Hasil latihan

### 1.7a

| No | Latihan | Hasil |
|---|---|---|
| 1 | Class `Siswa` dengan `status` dan `__str__` | benar |
| 2 | Beberapa instance, cetak `status()` dan object | benar |
| 3 | `Dompet` dengan `tambah`, `tarik`, custom exception | benar |
| 4 | Class attribute vs instance attribute dengan `__dict__` | benar |
| 5 | Class attribute mutable bocor, lalu diperbaiki | benar |
| 6 | Object tanpa `__str__` vs dengan `__str__` | benar |
| 7 | `isinstance` vs `type is` | benar |

### 1.7b

| No | Latihan | Hasil |
|---|---|---|
| 1 | `Hewan`, `Anjing`, `Kucing`, loop polymorphism | benar |
| 2 | `SiswaBerprestasi` dengan `super().__init__` dan override | benar |
| 3 | `Mobil` dan `Mesin` dengan composition, ganti mesin | benar |
| 4 | `cetak_status(obj)` untuk object apa pun dengan `.status()` | benar |
| 5 | `__eq__` dan `__hash__`, set hanya berisi satu object | benar |
| 6 | `__len__` dan `__getitem__` pada `Tim` | benar |
| 7 | `__add__` pada `Vektor` | benar |
| 8 | Custom exception `SaldoTidakCukup` di `Dompet` | benar |

---

## Pelajaran dari praktik

| Kejadian | Pelajaran |
|---|---|
| `praktik4.py` gagal karena `Siswa` tidak ada | setiap file adalah module dengan namespace sendiri |
| `latihan4.py` gagal karena `sb` tidak ada | variabel dari file lain tidak otomatis terlihat |
| Import file lain ikut mencetak output | kode level module dieksekusi saat import |
| `if __name__ == "__main__":` dipakai di file gabungan | kode eksekusi tidak jalan saat import |
| `self.mesin.nyala` menghasilkan bound method | method harus dipanggil dengan `()` |
| `a.sekolah = ...` tidak mengubah class | assignment membuat instance attribute |
| `b.siswa` ikut berubah setelah `a.siswa.append` | class attribute mutable dibagi semua instance |
| Set berisi satu object dengan data sama | `__eq__` dan `__hash__` harus konsisten |
| `print` memakai `__repr__` kalau `__str__` tidak ada | urutan fallback perlu diingat |
| `m.mesin = Mesin("Listrik")` berhasil | composition memudahkan penggantian bagian |
| `SaldoTidakCukup(ValueError)` lebih spesifik | custom exception sebaiknya turunan tipe yang sesuai |

---

## Yang sudah dipahami

- Class adalah cetakan, object adalah instance.
- `__init__` mengisi attribute, `self` menunjuk instance.
- Instance attribute dan class attribute berbeda.
- Class attribute mutable rawan bocor.
- `__str__` untuk `print`, `__repr__` untuk debugging dan REPL.
- `isinstance` mengenali subclass, `type is` tidak.
- Inheritance untuk hubungan is-a, composition untuk has-a.
- `super().__init__` wajib kalau anak butuh data induk.
- Polymorphism dan duck typing.
- `__eq__` membandingkan isi, `is` membandingkan identity.
- `__eq__` butuh `__hash__` kalau object dipakai di set atau dict.
- `__len__`, `__getitem__`, dan `__add__` membuat object bekerja dengan sintaks Python.
- Custom exception turunan `ValueError` lebih tepat untuk validasi nilai.
- Setiap file punya namespace sendiri, dan main guard mencegah efek samping saat import.

## Pertanyaan terbuka

- Bagaimana `@property` bekerja untuk getter dan setter?
- Kapan pakai `@staticmethod` dan `@classmethod`?
- Apa itu `dataclass` dan kapan menghemat kode?
- Bagaimana `__slots__` menghemat memory?
- Bagaimana membuat abstract base class dan `Protocol`?
- Bagaimana C3 linearization bekerja pada multiple inheritance?
- Kapan `__eq__` sebaiknya mengembalikan `NotImplemented`?
- Kapan `__iter__` lebih baik daripada hanya `__getitem__`?
- Bagaimana menyusun hierarki custom exception yang rapi?

## Berikutnya

Topik 1.8 Testing dan Git workflow: `assert`, `pytest`, test pertama, struktur test, dan alur commit yang disiplin.
