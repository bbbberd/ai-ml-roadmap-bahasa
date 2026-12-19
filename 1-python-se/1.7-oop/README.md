# Topik 1.7: OOP (Object-Oriented Programming)

**Navigasi:** [<< Previous: 1.6 Error handling](../1.6-error-handling/README.md) | [Daftar isi](../../README.md) | [Next: 1.8 Testing >>](../1.8-testing/README.md)

**Tujuan:** membungkus data dan perilaku dalam class, memilih inheritance atau composition, dan membuat object yang bekerja dengan operator Python.

**Prasyarat:** Topik 1.1 sampai 1.6.
**Catatan dan hasil latihan:** [`catatan.md`](./catatan.md)

Topik ini punya dua bagian:

| Bagian | Isi | Pertanyaan utama |
|---|---|---|
| 1.7a | class, object, attribute, method, `__init__`, custom exception | bagaimana membuat tipe data sendiri? |
| 1.7b | inheritance, composition, dunder method, polymorphism | bagaimana object berhubungan dan berperilaku? |

**Kode contoh dan latihan:**

| Bagian | File |
|---|---|
| 1.7a contoh | [`dompet.py`](./1.7a/dompet.py), [`kelas.py`](./1.7a/kelas.py), [`siswa.py`](./1.7a/siswa.py), [`sma.py`](./1.7a/sma.py) |
| 1.7a latihan | [`dompet.py`](./1.7a/latihan/dompet.py), [`mobil.py`](./1.7a/latihan/mobil.py), [`mutableBocor.py`](./1.7a/latihan/mutableBocor.py), [`siswa.py`](./1.7a/latihan/siswa.py), [`tanpa-dengan-str.py`](./1.7a/latihan/tanpa-dengan-str.py), [`latihanTerakhir.py`](./1.7a/latihan/latihanTerakhir.py) |
| 1.7b contoh | [`praktik1.py`](./1.7b/praktik1.py), [`praktik2.py`](./1.7b/praktik2.py), [`praktik3.py`](./1.7b/praktik3.py), [`praktik4.py`](./1.7b/praktik4.py), [`praktik5.py`](./1.7b/praktik5.py), [`praktik6.py`](./1.7b/praktik6.py), [`praktik7.py`](./1.7b/praktik7.py) |
| 1.7b latihan | [`latihan.py`](./1.7b/latihan/latihan.py) |

---

## 1. Kenapa OOP ada

Tanpa class, data dan perilaku terpisah. Kamu punya `dict` berisi `nama` dan `nilai`, lalu fungsi-fungsi terpisah yang harus menerima dict itu. Semakin banyak jenis data, semakin sulit menjaga konsistensi.

**OOP** membungkus data dan perilaku dalam satu unit bernama **object**. **Class** adalah cetakannya, **object** adalah hasil cetaknya.

```
Class Siswa (cetakan)
+---------------------------+
| data: nama, nilai         |
| perilaku: status()        |
+---------------------------+
          |
          |  Siswa("Berd", 90)
          v
Object 1                 Object 2
+------------------+     +------------------+
| nama = "Berd"    |     | nama = "Sari"    |
| nilai = 90       |     | nilai = 80       |
| status() -> lulus|     | status() -> lulus|
+------------------+     +------------------+
```

Satu class, banyak object dengan data berbeda.

---

## 2. Istilah inti

| Istilah | Arti |
|---|---|
| **Class** | Cetakan atau tipe yang mendefinisikan attribute dan method |
| **Object** / **instance** | Nilai konkret yang dibuat dari class |
| **Attribute** | Data yang menempel pada object, misalnya `self.nama` |
| **Method** | Function yang didefinisikan di dalam class |
| **`self`** | Reference ke instance yang sedang dipakai |
| **`__init__`** | Initializer, dipanggil otomatis saat object dibuat |
| **Instance attribute** | Attribute milik satu object |
| **Class attribute** | Attribute milik class, dipakai bersama semua instance |
| **Dunder method** | Method dengan nama `__...__`, dipanggil Python untuk operasi tertentu |
| **Custom exception** | Class exception buatan sendiri, turunan `Exception` atau `ValueError` |

`__init__` sering disebut **constructor**, tapi tugasnya menginisialisasi object setelah object dibuat. Pembuatan object sendiri dilakukan `__new__`, yang hampir tidak pernah kamu tulis sendiri.

---

## 3. Class dan object (1.7a)

### Sintaks class

```python
class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self, batas=60):
        if self.nilai is None:
            return "belum dinilai"
        if self.nilai >= batas:
            return "lulus"
        return "tidak lulus"

    def __str__(self):
        return f"{self.nama}: {self.status()}"

s = Siswa("Berd", 90)
print(s.nama)       # Berd
print(s.nilai)      # 90
print(s.status())   # lulus
print(s)            # Berd: lulus
```

| Bagian | Arti |
|---|---|
| `class Siswa:` | membuat class dan mengikat nama `Siswa` |
| `def __init__(self, ...)` | menyiapkan attribute saat object dibuat |
| `self.nama = nama` | menyimpan nilai ke instance |
| `def status(self, ...)` | method; `self` menunjuk instance |
| `s = Siswa(...)` | membuat instance, `__init__` jalan otomatis |
| `s.status()` | memanggil method, `s` otomatis menjadi `self` |
| `__str__` | menentukan hasil `print(s)` dan `str(s)` |

`self` bukan kata kunci ajaib. Dia parameter biasa, hanya namanya sudah disepakati `self`. `s.status()` sebenarnya setara dengan `Siswa.status(s)`.

### Contoh 1: class dasar

```python
class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self, batas=60):
        if self.nilai is None:
            return "belum dinilai"
        if self.nilai >= batas:
            return "lulus"
        return "tidak lulus"

    def __str__(self):
        return f"{self.nama}: {self.status()}"

a = Siswa("Berd", 90)
b = Siswa("Sari", 55)
print(a)
print(b)
```

```
Berd: lulus
Sari: tidak lulus
```

- Setiap instance punya `nama` dan `nilai` sendiri.
- `status()` memakai data instance lewat `self`.
- `__str__` membuat `print` menghasilkan teks yang enak dibaca.

Tanpa `__str__`, `print(a)` menghasilkan sesuatu seperti `<__main__.Siswa object at 0x7f...>`.

### Contoh 2: attribute dan method

```python
class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def tambah(self, jumlah):
        self.saldo += jumlah

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            raise ValueError(f"saldo tidak cukup: {self.saldo} < {jumlah}")
        self.saldo -= jumlah

d = Dompet(10000)
d.tambah(5000)
print(d.saldo)    # 15000
d.tarik(7000)
print(d.saldo)    # 8000
```

Method bisa mengubah attribute instance. `self.saldo += jumlah` sama dengan `self.saldo = self.saldo + jumlah`.

### Contoh 3: class attribute vs instance attribute

```python
class Siswa:
    sekolah = "SMA 1"          # class attribute

    def __init__(self, nama):
        self.nama = nama        # instance attribute

a = Siswa("Berd")
b = Siswa("Sari")

print(a.sekolah)       # SMA 1
print(b.sekolah)       # SMA 1

a.sekolah = "SMA 2"    # membuat instance attribute baru
print(a.sekolah)       # SMA 2
print(b.sekolah)       # SMA 1
print(Siswa.sekolah)   # SMA 1
```

```
Siswa.sekolah = "SMA 1"
        |
        +--> a.sekolah (belum punya sendiri) -> SMA 1
        +--> b.sekolah (belum punya sendiri) -> SMA 1

a.sekolah = "SMA 2"   -> a punya attribute sendiri, menutupi class attribute
```

Assignment ke `a.sekolah` **tidak** mengubah class. Dia membuat attribute baru di instance `a`.

### Contoh 4: jebakan class attribute mutable

```python
class Kelas:
    siswa = []                  # class attribute, satu list

    def tambah(self, nama):
        self.siswa.append(nama)

a = Kelas()
b = Kelas()
a.tambah("Berd")
print(b.siswa)   # ['Berd']  <- bocor
```

```
Kelas.siswa --> list A
                  ^
                  |
        a.siswa --+-- b.siswa
```

Semua instance membaca list yang sama. Ini pola yang sama dengan default argument mutable di 1.4 dan `[[0] * 3] * 2` di 1.5.

Perbaikan, buat di `__init__`:

```python
class Kelas:
    def __init__(self):
        self.siswa = []

    def tambah(self, nama):
        self.siswa.append(nama)
```

### Contoh 5: `__str__` dan `__repr__`

```python
class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"{self.nama}: {self.nilai}"

    def __repr__(self):
        return f"Siswa({self.nama!r}, {self.nilai!r})"

s = Siswa("Berd", 90)
print(s)       # Berd: 90        <- __str__
s              # Siswa('Berd', 90) <- __repr__ di REPL
```

- `print()` memakai `__str__`.
- REPL memakai `__repr__`.
- `__repr__` sebaiknya cukup jelas untuk debugging.
- Kalau `__str__` tidak ada, `print` jatuh ke `__repr__`.

### Contoh 6: custom exception

```python
class SaldoTidakCukup(ValueError):
    pass


class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            raise SaldoTidakCukup(f"saldo {self.saldo} < {jumlah}")
        self.saldo -= jumlah
```

```python
d = Dompet(5000)
try:
    d.tarik(10000)
except SaldoTidakCukup as e:
    print("gagal:", e)
```

```
gagal: saldo 5000 < 10000
```

`SaldoTidakCukup` adalah class turunan `ValueError`. `pass` berarti tidak ada isi tambahan, hanya mewarisi perilaku `ValueError`. Pemanggil bisa menangkap tipe yang spesifik, atau `ValueError` kalau tidak butuh detail.

Turunkan custom exception dari `Exception` atau subclass-nya. Jangan turunkan dari `BaseException`, karena itu akan ikut menangkap `KeyboardInterrupt` dan `SystemExit` pada handler yang terlalu umum.

### Contoh 7: `isinstance`

```python
class Siswa:
    pass

s = Siswa()
print(isinstance(s, Siswa))   # True
print(type(s) is Siswa)       # True
```

`isinstance` juga `True` untuk subclass. `type(s) is Siswa` hanya `True` kalau tipenya persis `Siswa`. Untuk pengecekan umum, `isinstance` lebih fleksibel.

### Di bawah hood: class dan object

- `class` adalah statement yang membuat **class object** dan mengikat namanya.
- `Siswa("Berd", 90)` membuat instance, lalu memanggil `__init__` dengan instance itu sebagai `self`.
- Setiap instance normal punya `__dict__`, yaitu mapping attribute miliknya.

```
s = Siswa("Berd", 90)

s.__dict__     ->  {"nama": "Berd", "nilai": 90}
Siswa.__dict__ ->  {"__init__": ..., "status": ..., "sekolah": "SMA 1", ...}
```

- Attribute lookup: cek instance `__dict__` dulu, lalu class, lalu parent class lewat MRO.
- Method lookup menghasilkan **bound method**: `s.status` mengikat `s` sebagai `self`.
- `__str__` dipakai oleh `str()` dan `print()`. `__repr__` dipakai REPL dan debugging. Kalau `__str__` tidak ada, `print` jatuh ke `__repr__`.
- `==` default membandingkan **identity**, bukan isi. `a == b` untuk dua object berbeda dengan data sama menghasilkan `False`, kecuali kamu mendefinisikan `__eq__`.
- Setiap instance membawa overhead `__dict__`. Untuk jutaan object kecil, ini bisa terasa. `__slots__` dan `dataclass` membahas penghematan nanti.

### Biaya class dan object

| Aspek | Konsekuensi |
|---|---|
| Attribute lookup | sedikit lebih lambat dari variabel lokal, karena mencari di `__dict__` lalu class |
| Method call | ada overhead bound method, kecil untuk kode aplikasi |
| Memory | tiap instance punya `__dict__`, lebih besar dari tuple atau list sederhana |
| `__slots__` | menghapus `__dict__`, hemat memory, tapi attribute terbatas |
| `isinstance` | murah, aman dipakai |
| Class attribute mutable | hemat memory, tapi rawan bocor antar instance |

OOP bukan gratis. Pakai saat dia memberi kejelasan: data dan perilaku memang satu unit, atau ada banyak object dengan bentuk sama.

### Jebakan class dan object

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| Lupa `self` di parameter | `TypeError` saat method dipanggil | `def method(self, ...)` |
| Lupa `self.` saat menulis attribute | attribute jadi variabel lokal, hilang setelah method | `self.nama = nama` |
| `__init__` mengembalikan nilai | `TypeError: __init__() should return None` | jangan `return` nilai di `__init__` |
| Class attribute mutable | semua instance berbagi data | buat di `__init__` |
| `a.attr = ...` dikira mengubah class | instance lain tidak berubah | ubah `Class.attr` kalau memang mau global |
| `print(obj)` tanpa `__str__` | alamat memory, bukan data | definisikan `__str__` |
| `==` dikira membandingkan isi | `False` untuk data sama | definisikan `__eq__` |
| Nama class menutupi built-in | `class list:` membingungkan | pakai nama yang jelas |
| Memanggil method dari class tanpa instance | `Siswa.status()` kekurangan `self` | panggil lewat instance, atau kirim instance |
| Custom exception turunan `BaseException` | menangkap semua hal, termasuk Ctrl+C | turunkan dari `Exception` atau `ValueError` |

---

## 4. Inheritance, composition, dan dunder method (1.7b)

### Kenapa inheritance dan composition ada

Dua class sering punya perilaku yang sama. Kamu punya dua pilihan:

- **Inheritance** (`is-a`): `Anjing` **adalah** `Hewan`. Anak mewarisi data dan method induk.
- **Composition** (`has-a`): `Mobil` **punya** `Mesin`. Object menyimpan object lain sebagai attribute.

```
INHERITANCE (is-a)              COMPOSITION (has-a)

Hewan                           Mobil
├── Anjing                      └── mesin: Mesin
└── Kucing                          ├── tenaga
                                    └── nyala()
```

Aturannya sederhana: kalau hubungannya "adalah", pakai inheritance. Kalau "punya" atau "menggunakan", pakai composition.

**Polymorphism** artinya satu interface, banyak perilaku. Kamu memanggil `h.bersuara()`, hasilnya berbeda tergantung object-nya. Pemanggil tidak perlu tahu jenisnya.

### Sintaks inheritance

```python
class Induk:
    def __init__(self, nama):
        self.nama = nama

    def sapa(self):
        return f"Halo, {self.nama}"


class Anak(Induk):
    def __init__(self, nama, umur):
        super().__init__(nama)
        self.umur = umur

    def sapa(self):
        dasar = super().sapa()
        return f"{dasar}. Umur {self.umur}."
```

| Bagian | Arti |
|---|---|
| `class Anak(Induk):` | `Anak` mewarisi `Induk` |
| `super().__init__(nama)` | memanggil initializer induk |
| `super().sapa()` | memanggil method induk yang di-override |
| `def sapa(self)` di anak | **override**, menimpa versi induk |
| `isinstance(anak, Induk)` | `True`, karena anak adalah induk |
| `Anak.__mro__` | urutan pencarian method |

Kalau anak tidak mendefinisikan `__init__`, dia memakai `__init__` induk. Kalau anak mendefinisikan `__init__`, dia **harus** memanggil `super().__init__(...)` kalau masih butuh data induk.

### Sintaks composition

```python
class Mesin:
    def __init__(self, tenaga):
        self.tenaga = tenaga

    def nyala(self):
        return f"mesin {self.tenaga} hp menyala"


class Mobil:
    def __init__(self, nama, mesin):
        self.nama = nama
        self.mesin = mesin      # composition

    def nyalakan(self):
        return f"{self.nama}: {self.mesin.nyala()}"
```

`Mobil` tidak mewarisi `Mesin`. Dia **memegang** object `Mesin`. Keuntungannya: mesin bisa diganti tanpa mengubah class `Mobil`.

### Contoh 1: inheritance dan polymorphism

```python
class Hewan:
    def __init__(self, nama):
        self.nama = nama

    def bersuara(self):
        return "..."

    def __str__(self):
        return f"{self.nama}: {self.bersuara()}"


class Anjing(Hewan):
    def bersuara(self):
        return "guk"


class Kucing(Hewan):
    def bersuara(self):
        return "meong"


hewan = [Anjing("Bobi"), Kucing("Mimi")]
for h in hewan:
    print(h)
```

```
Bobi: guk
Mimi: meong
```

- `Anjing` dan `Kucing` mewarisi `__init__` dan `__str__`.
- Keduanya meng-override `bersuara`.
- Loop memanggil `print(h)`, dan `__str__` memanggil `bersuara` milik object yang tepat.

Ini **polymorphism**: satu pemanggilan, perilaku berbeda.

### Contoh 2: `super().__init__`

```python
class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self):
        return "lulus" if self.nilai >= 60 else "tidak lulus"


class SiswaBerprestasi(Siswa):
    def __init__(self, nama, nilai, beasiswa):
        super().__init__(nama, nilai)
        self.beasiswa = beasiswa

    def status(self):
        dasar = super().status()
        if self.beasiswa:
            return dasar + " (beasiswa)"
        return dasar

s = SiswaBerprestasi("Berd", 90, True)
print(s.nama, s.nilai, s.beasiswa)   # Berd 90 True
print(s.status())                    # lulus (beasiswa)
```

Tanpa `super().__init__(nama, nilai)`, `self.nama` dan `self.nilai` tidak pernah dibuat. Saat `status()` dijalankan, hasilnya `AttributeError`.

### Contoh 3: composition

```python
class Mesin:
    def __init__(self, tenaga):
        self.tenaga = tenaga

    def nyala(self):
        return f"mesin {self.tenaga} hp menyala"


class Mobil:
    def __init__(self, nama, mesin):
        self.nama = nama
        self.mesin = mesin

    def nyalakan(self):
        return f"{self.nama}: {self.mesin.nyala()}"


m = Mobil("Avanza", Mesin(100))
print(m.nyalakan())   # Avanza: mesin 100 hp menyala
```

```
Mobil
├── nama: "Avanza"
└── mesin --> Mesin
              └── tenaga: 100
```

`Mobil` bukan `Mesin`. `Mobil` **punya** `Mesin`. Kalau nanti butuh mesin listrik, kamu cukup membuat class `MesinListrik` dengan method `nyala()` yang sama.

### Contoh 4: duck typing

```python
class Siswa:
    def status(self):
        return "lulus"


class Robot:
    def status(self):
        return "aktif"


def cetak_status(obj):
    print(obj.status())


cetak_status(Siswa())   # lulus
cetak_status(Robot())   # aktif
```

Python tidak memeriksa tipe saat memanggil `obj.status()`. Selama object punya method itu, pemanggilan berhasil. Ini **duck typing**: "kalau jalannya seperti bebek dan bersuara seperti bebek, anggap bebek".

Kalau object tidak punya `status()`, hasilnya `AttributeError`. Duck typing fleksibel, tapi error-nya baru muncul saat runtime.

### Contoh 5: `__eq__` dan `__hash__`

```python
class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __eq__(self, other):
        if not isinstance(other, Siswa):
            return False
        return self.nama == other.nama and self.nilai == other.nilai

    def __hash__(self):
        return hash((self.nama, self.nilai))


a = Siswa("Berd", 90)
b = Siswa("Berd", 90)

print(a == b)          # True
print(a is b)          # False
print(len({a, b}))     # 1, karena eq dan hash sama
```

- Default `==` membandingkan identity. Dengan `__eq__`, isi yang dibandingkan.
- Mendefinisikan `__eq__` membuat `__hash__` menjadi `None`, sehingga object tidak bisa dipakai di set atau sebagai dict key. Karena itu `__hash__` didefinisikan ulang.
- `__hash__` harus konsisten dengan `__eq__`: object yang sama harus punya hash yang sama.

Untuk perbandingan dengan tipe lain, `False` cukup di tahap ini. Di kode yang lebih serius, `NotImplemented` lebih tepat agar Python bisa mencoba perbandingan dari sisi lain.

### Contoh 6: `__len__` dan `__getitem__`

```python
class Tim:
    def __init__(self, anggota):
        self.anggota = anggota

    def __len__(self):
        return len(self.anggota)

    def __getitem__(self, index):
        return self.anggota[index]


t = Tim(["Berd", "Sari"])
print(len(t))    # 2
print(t[0])      # Berd
print(t[-1])     # Sari
```

`len(t)` memanggil `__len__`. `t[0]` memanggil `__getitem__`. Index negatif ikut bekerja karena diteruskan ke list.

Kalau object hanya punya `__getitem__`, `for` masih bisa bekerja dengan mencoba index 0, 1, 2, sampai `IndexError`. Ini disebut sequence protocol, tapi `__iter__` lebih eksplisit untuk iterasi.

### Contoh 7: `__add__`

```python
class Vektor:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vektor(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"


print(Vektor(1, 2) + Vektor(3, 4))   # (4, 6)
```

`+` memanggil `__add__`. Hasilnya object `Vektor` baru, bukan mutasi. Ini **operator overloading**: memberi arti pada operator untuk tipe buatanmu.

### Dunder method yang sering dipakai

| Dunder | Dipanggil saat | Contoh pemakaian |
|---|---|---|
| `__init__` | object dibuat | `Siswa("Berd", 90)` |
| `__str__` | `str()`, `print()` | teks ramah |
| `__repr__` | REPL, debugging | representasi teknis |
| `__eq__` | `==` | bandingkan isi |
| `__hash__` | `hash()`, set, dict key | hash dari field |
| `__len__` | `len()` | jumlah item |
| `__getitem__` | `obj[i]` | akses index |
| `__add__` | `+` | gabung atau jumlah |
| `__lt__` | `<`, `sorted()` | urutan |
| `__iter__` | `for` | iterasi |
| `__enter__`, `__exit__` | `with` | resource, nanti |

Aturan: hanya overload operator kalau artinya jelas. `Vektor + Vektor` jelas. `Siswa + Siswa` tidak jelas, jadi jangan.

### Di bawah hood: MRO

**MRO** (Method Resolution Order) adalah urutan Python mencari attribute dan method.

```
SiswaBerprestasi -> Siswa -> object
```

```python
class Siswa:
    pass

class SiswaBerprestasi(Siswa):
    pass

print(SiswaBerprestasi.__mro__)
```

```
(<class '__main__.SiswaBerprestasi'>, <class '__main__.Siswa'>, <class 'object'>)
```

Pencarian attribute:

```
instance.__dict__  ->  class  ->  parent  ->  object
```

`super()` tidak sekadar "induk". Dia melanjutkan pencarian **setelah class saat ini di MRO**. Pada single inheritance, hasilnya sama dengan induk. Pada multiple inheritance, ini penting.

### Multiple inheritance

```python
class A:
    pass

class B:
    pass

class C(A, B):
    pass
```

Python menggabungkan MRO dengan aturan C3 linearization. Ini bisa rumit. Untuk sekarang, hindari multiple inheritance kecuali benar-benar perlu. Composition biasanya lebih jelas.

### Duck typing dan interface

Python tidak punya pengecekan interface saat compile. Yang penting adalah method tersedia saat runtime. Ini membuat kode fleksibel, tapi error baru terlihat saat dijalankan. Type hint dan `Protocol` nanti membantu, tapi itu topik lanjutan.

### Biaya inheritance dan composition

| Aspek | Konsekuensi |
|---|---|
| Attribute lookup | menelusuri instance, class, lalu MRO; MRO di-cache, biasanya murah |
| Inheritance yang dalam | lookup lebih panjang, kode lebih sulit dilacak |
| Composition | satu lapisan indirection tambahan, tapi lebih mudah diganti dan diuji |
| Method override | fleksibel, tapi perilaku bisa sulit diprediksi kalau hierarki dalam |
| `__eq__` / `__hash__` | hashing menambah kerja; object mutable sebagai key berbahaya |
| `__len__` | sebaiknya O(1); kalau menghitung ulang tiap panggilan, pertimbangkan cache |
| Operator overloading | kode ringkas, tapi bisa mengejutkan kalau semantiknya tidak wajar |

Aturan praktis: hierarki dangkal, composition untuk "has-a", inheritance hanya untuk "is-a" yang benar-benar stabil.

### Jebakan inheritance dan composition

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| `class Mobil(Mesin)` | hubungan is-a salah | `Mobil` punya `mesin` sebagai attribute |
| Lupa `super().__init__` | `AttributeError` pada field induk | panggil `super().__init__(...)` |
| Override tanpa `super()` | perilaku induk hilang | panggil `super().method()` kalau perlu |
| Class attribute mutable di induk | semua anak dan instance berbagi | buat di `__init__` |
| Hierarki terlalu dalam | sulit dilacak | perkecil, pindah ke composition |
| Multiple inheritance tanpa paham MRO | method tak terduga | hindari, atau baca `__mro__` |
| `isinstance` vs `type` | subclass tidak dikenali | `isinstance` untuk pengecekan umum |
| `__eq__` tanpa `__hash__` | object tidak bisa masuk set/dict | definisikan `__hash__` |
| Hash berubah setelah mutasi | key dict tidak ditemukan | jangan jadikan object mutable sebagai key |
| Operator overloading tidak wajar | kode membingungkan | overload hanya untuk semantik jelas |
| `__len__` mengembalikan bukan int | `TypeError` | kembalikan int >= 0 |
| `__getitem__` tidak menangani index | `IndexError` tak terduga | teruskan ke list, atau tangani sendiri |

---

## 5. Ringkasan

| Kebutuhan | Pilih | Alasan |
|---|---|---|
| Banyak data dengan bentuk sama | class | satu cetakan, banyak instance |
| Data dan perilaku satu unit | class | method mengakses data lewat `self` |
| Hubungan "adalah" | inheritance | anak mewarisi induk |
| Hubungan "punya" | composition | object menyimpan object lain |
| Perilaku berbeda dengan interface sama | polymorphism | pemanggil tidak perlu tahu tipe |
| Object ingin bisa dicetak | `__str__` | `print` menghasilkan teks |
| Object ingin dibandingkan isinya | `__eq__` | `==` membandingkan field |
| Object ingin dipakai di set/dict | `__eq__` + `__hash__` | hash konsisten dengan equality |
| Object ingin seperti sequence | `__len__` + `__getitem__` | `len()`, `obj[i]`, `for` |
| Error khusus | custom exception | pemanggil bisa menangkap tipe spesifik |

Yang belum dibahas di topik ini: `@property`, `@staticmethod`, `@classmethod`, `dataclass`, `__slots__`, abstract base class, `Protocol`, dan multiple inheritance yang serius. Itu muncul saat dibutuhkan di phase berikutnya.

---

## 6. Latihan (opsional)

**Wajib:** ketik dan jalankan ketujuh contoh 1.7a dan ketujuh contoh 1.7b.

**Opsional, tanpa deadline:**

1. Buat class `Siswa` dengan `nama`, `nilai`, method `status(batas=60)`, dan `__str__`.
2. Buat beberapa instance, cetak `status()` dan `print(obj)`.
3. Buat class `Dompet` dengan `saldo`, `tambah()`, `tarik()`, dan custom exception `SaldoTidakCukup`.
4. Buktikan class attribute vs instance attribute dengan `__dict__`.
5. Buktikan class attribute mutable bocor, lalu perbaiki dengan `__init__`.
6. Buat object tanpa `__str__`, cetak, lalu tambahkan `__str__` dan bandingkan.
7. Cek `isinstance(obj, Class)` dan `type(obj) is Class`.
8. Buat `Hewan`, `Anjing`, `Kucing`, lalu loop polymorphism.
9. Buat `SiswaBerprestasi` dengan `super().__init__` dan override `status`.
10. Buat `Mobil` dan `Mesin` dengan composition, lalu ganti `Mesin` tanpa mengubah `Mobil`.
11. Buat fungsi `cetak_status(obj)` yang menerima object apa pun dengan `.status()`.
12. Tambahkan `__eq__` dan `__hash__` pada `Siswa`, buktikan set hanya berisi satu object.
13. Tambahkan `__len__` dan `__getitem__` pada `Tim`.
14. Tambahkan `__add__` pada `Vektor`, lalu jumlahkan dua vektor.
15. Buat custom exception `SaldoTidakCukup` dan gunakan di class `Dompet`.

Tidak perlu dikumpulkan.

---

## 7. Checklist

- [ ] Bisa menjelaskan beda class dan object.
- [ ] Bisa menjelaskan fungsi `self`.
- [ ] Bisa menjelaskan apa yang dilakukan `__init__`.
- [ ] Bisa membedakan instance attribute dan class attribute.
- [ ] Bisa menjelaskan kenapa class attribute mutable berbahaya.
- [ ] Bisa menjelaskan `__str__` vs `__repr__`.
- [ ] Bisa membuat custom exception sederhana.
- [ ] Bisa menjelaskan kenapa `==` default bukan perbandingan isi.
- [ ] Bisa menjelaskan `is-a` vs `has-a`.
- [ ] Bisa menjelaskan fungsi `super().__init__`.
- [ ] Bisa membaca `__mro__`.
- [ ] Bisa menjelaskan polymorphism dan duck typing.
- [ ] Bisa menjelaskan `__eq__` vs `is`.
- [ ] Bisa menjelaskan kenapa `__eq__` butuh `__hash__`.
- [ ] Bisa memilih inheritance atau composition untuk kasus sederhana.
- [ ] Bisa menjelaskan kenapa operator overloading bisa berbahaya.

---

## 8. Referensi resmi

- Class: <https://docs.python.org/3/tutorial/classes.html>
- Inheritance: <https://docs.python.org/3/tutorial/classes.html#inheritance>
- `super()`: <https://docs.python.org/3/library/functions.html#super>
- MRO: <https://docs.python.org/3/glossary.html#term-method-resolution-order>
- Data model, dunder: <https://docs.python.org/3/reference/datamodel.html>
- `__hash__`: <https://docs.python.org/3/reference/datamodel.html#object.__hash__>
- Custom exception: <https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions>
- Duck typing: <https://docs.python.org/3/glossary.html#term-duck-typing>
- `isinstance`: <https://docs.python.org/3/library/functions.html#isinstance>

---

**Navigasi:** [<< Previous: 1.6 Error handling](../1.6-error-handling/README.md) | [Daftar isi](../../README.md) | [Next: 1.8 Testing >>](../1.8-testing/README.md)
