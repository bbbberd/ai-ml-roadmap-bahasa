# Topik 1.3: Control flow

**Navigasi:** [<< Previous: 1.2 Names & objects](../1.2-variabel/README.md) | [Daftar isi](../../README.md) | [Next: 1.4 Functions >>](../1.4-fungsi/README.md)

**Tujuan:** program bisa memilih (`if`) dan mengulang (`for`, `while`).

**Prasyarat:** Topik 1.1, 1.2.
**Kode latihan:** [`nilai.py`](./nilai.py) · **Catatan:** [`catatan.md`](./catatan.md)

---

## 1. Kenapa ini ada

Tanpa cabang dan loop, program hanya bisa melakukan hal yang sama untuk input yang sama. `if` menangani input berbeda, loop menangani jumlah data berapa pun dengan satu potongan kode.

```
Alur lurus              Dengan control flow
1 -> 2 -> 3 -> selesai   1 -> (kondisi?) -> cabang A / B -> ...
                         1 -> (masih ada data?) -> ulang
```

---

## 2. Referensi sintaks

### Percabangan

| Bentuk | Contoh |
|---|---|
| `if` | `if nilai >= 60:` |
| `if` / `else` | `if nilai is None:` ... `else:` |
| `if` / `elif` / `else` | rantai, hanya satu blok yang jalan |
| ternary (satu baris) | `status = "lulus" if nilai >= 60 else "tidak lulus"` |

### Perulangan

| Bentuk | Arti |
|---|---|
| `for x in data:` | ambil item satu per satu |
| `for i in range(n):` | `0` sampai `n-1` |
| `for i in range(a, b):` | `a` sampai `b-1` |
| `for i, x in enumerate(data, start=1):` | item + nomornya |
| `while kondisi:` | ulang selama kondisi True |
| `break` | keluar dari loop |
| `continue` | lewati sisa putaran ini, lanjut putaran berikutnya |

### Operator yang dipakai di kondisi

| Operator | Arti |
|---|---|
| `==`, `!=` | sama, tidak sama |
| `<`, `<=`, `>`, `>=` | perbandingan |
| `and`, `or`, `not` | logika, short-circuit |
| `x is None` | cek "tidak ada nilai" |
| `in` | keanggotaan: `"a" in ["a","b"]` |

### Truthiness

Nilai yang dianggap **False**: `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`.
Selain itu **True**.

```python
if daftar:          # True kalau daftar tidak kosong
if nilai is None:   # AMAN kalau 0 adalah nilai yang sah
if nilai:           # BAHAYA: 0 juga masuk sini
```

---

## 3. Contoh beranotasi

### Contoh 1: cabang dengan `if` / `elif` / `else`

```python
nilai = 55
if nilai is None:
    status = "belum dinilai"
elif nilai >= 60:
    status = "lulus"
else:
    status = "tidak lulus"
print(status)
```

- Cek `None` **paling awal**. Kalau tidak, `None >= 60` melempar `TypeError`.
- `elif` hanya dicek kalau kondisi sebelumnya False. Hanya satu blok yang jalan.
- Urutan penting: kondisi dicek dari atas, yang pertama cocok menang.

### Contoh 2: `for` + `enumerate`

```python
peserta = ["Berd", "Sari"]
for nomor, nama in enumerate(peserta, start=1):
    print(f"{nomor}. {nama}")
```

- `enumerate` memberi pasangan `(nomor, item)`.
- `f"{nomor}. {nama}"` adalah f-string, cara menyisipkan nilai ke teks.
- Tidak perlu `range(len(...))` dan tidak perlu indeks manual.

### Contoh 3: `while` + `break`

```python
i = 0
while i < len(peserta):
    if peserta[i] == "Sari":
        print("ketemu")
        break
    i += 1
```

- `i += 1` **wajib** ada di setiap jalur yang tidak `break`, kalau tidak infinite loop.
- `break` keluar dari loop terdalam saja.

---

## 4. Cara lain dan biayanya

| Cara | Kapan dipakai | Biaya / catatan |
|---|---|---|
| `for x in data` | default untuk semua iterasi | paling jelas |
| `for i in range(len(data))` | hampir tidak pernah | butuh indeks manual, mudah off-by-one |
| `enumerate(data)` | butuh nomor urut | sedikit lebih lambat dari `for` biasa, tapi jelas |
| `zip(a, b)` | dua list berjalan bersamaan | berhenti di list terpendek |
| `any(kondisi for x in data)` | "apakah ada satu yang memenuhi?" | berhenti di temuan pertama |
| `all(kondisi for x in data)` | "apakah semua memenuhi?" | berhenti di kegagalan pertama |
| list comprehension | membentuk list baru dari loop | biasanya lebih cepat dari loop manual, ingat biaya memory |
| `while` | jumlah putaran tidak diketahui di depan | risiko infinite loop |
| nested loop | data dua dimensi | biaya n x m, cepat membesar |

Pratinjau comprehension (dibahas detail nanti):

```python
lulus = [n for n, v in siswa if v is not None and v >= 60]
```

---

## 5. Jebakan umum

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| `range(a, b)` eksklusif | item terakhir hilang | ingat `[a, b)` |
| `if nilai:` | `0` dianggap "tidak ada" | `is None` untuk cek ketiadaan |
| ubah list saat di-loop | item terlewat | buat list baru |
| `while` tanpa perubahan kondisi | program menggantung | pastikan ada yang mengubah kondisi, atau `break` |
| `break` di nested loop | hanya keluar dari loop dalam | pakai flag atau pindahkan ke fungsi |
| loop variable bocor | `i`/`nama` masih ada setelah loop | jangan andalkan nilai setelah loop |
| `and` / `or` mengembalikan operand | `0 or "x"` hasilnya `"x"` | jangan dipakai sebagai pengganti logika boolean tanpa sadar |

---

## 6. Biaya

- Setiap iterasi adalah kerja nyata. 1 juta iterasi di Python = 1 juta langkah VM.
- Nested loop: `n x m`. 1.000 x 1.000 = 1.000.000 iterasi.
- `range` malas (lazy): `range(10**9)` tidak memakan memory besar.
- Keluar lebih awal (`break`, `any`, `all`) menghemat kerja.
- Ukur, jangan menebak. Nanti pakai `time.perf_counter()`.

## 7. Ringkasan

| Kebutuhan | Pilih | Alasan |
|---|---|---|
| Ulang semua item | `for x in data` | paling jelas, tanpa indeks manual |
| Butuh nomor urut | `enumerate(data, start=1)` | hasil pasangan `(nomor, item)` |
| Butuh indeks | `range(len(data))` | hanya kalau indeks dipakai, rawan `off-by-one` |
| Dua list berjalan bersamaan | `zip(a, b)` | berhenti di list terpendek |
| Jumlah putaran tidak diketahui | `while` | wajib ada yang mengubah kondisi atau `break` |
| Cek ketiadaan nilai | `x is None` | `0` adalah nilai sah, bukan kosong |
| Ada satu yang memenuhi | `any(...)` | berhenti di temuan pertama |
| Semua harus memenuhi | `all(...)` | berhenti di kegagalan pertama |
| Bentuk list baru dari loop | list comprehension | ringkas, tapi ada biaya memory |
| Keluar lebih awal | `break` | hemat kerja, hanya keluar dari loop terdalam |

Glossary singkat:

| Istilah | Arti |
|---|---|
| **Truthiness** | Penilaian nilai sebagai True atau False saat dipakai sebagai kondisi |
| **Falsy** | `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()` |
| **Truthy** | Semua nilai yang tidak termasuk falsy |
| **Short-circuit** | `and` / `or` berhenti begitu hasil akhirnya pasti |
| **Lazy** | Nilai dibuat saat dibutuhkan, bukan semuanya di awal |
| **Off-by-one** | Salah index satu langkah karena lupa bahwa `range(a, b)` eksklusif di `b` |
| **Nested loop** | Loop di dalam loop, biayanya `n x m` |

Yang belum dibahas detail di topik ini: comprehension lanjutan, `match`, dan iterasi async. Muncul saat dibutuhkan.

---

---

## 8. Latihan (opsional)

Soal lengkap ada di riwayat sesi. Ringkasnya:

1. Klasifikasi daftar `(nama, nilai)` dengan `if` / `elif` / `else`, tangani `None` dan `0`.
2. Cari siswa pertama yang gagal dengan `while` + `break`.
3. Uji empat kasus batas: kosong, satu siswa, semua lulus, semua `None`.

Kalau ingin berlatih sendiri, cukup tulis ulang contoh di atas lalu ubah datanya. Tidak ada deadline.

---

## 9. Checklist

- [ ] Bisa menjelaskan hasil `range(1, 5)` dan alasannya.
- [ ] Bisa menjelaskan kenapa `if nilai:` berbahaya.
- [ ] Bisa menulis loop yang pasti berhenti.
- [ ] Bisa menyebut dua cara mengulang list dan kapan memilihnya.

---

## 10. Referensi resmi

- <https://docs.python.org/3/tutorial/controlflow.html>
- <https://docs.python.org/3/library/functions.html#enumerate>
- <https://docs.python.org/3/library/stdtypes.html#range>

---

**Navigasi:** [<< Previous: 1.2 Names & objects](../1.2-variabel/README.md) | [Daftar isi](../../README.md) | [Next: 1.4 Functions >>](../1.4-fungsi/README.md)
