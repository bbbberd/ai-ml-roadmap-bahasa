# Catatan: 1.3 Control flow

> Ditulis ulang oleh mentor dari log sesi. Silakan koreksi dan tambah sendiri.

---

## Error yang ditemui

### 1. `TypeError: '>=' not supported between instances of 'list' and 'int'`

```python
elif siswa >= 60:
```

| Pertanyaan | Jawaban |
|---|---|
| Fase | runtime |
| Apa yang salah | membandingkan **seluruh list** dengan angka, bukan satu nilai siswa |
| Cara membaca pesan | pesan menyebut **tipe**, bukan nama variabel. `'list' and 'int'` berarti salah satu operand adalah wadah, bukan isinya |
| Perbaikan | unpack dulu: `nama, nilai = siswa[i]`, lalu bandingkan `nilai` |

### 2. `NameError: name 'tidak_lulus' is not defined`

Penyebab: `tidak_lulus` diinisialisasi **di dalam** `else:`, sementara blok ringkasan memakainya **di luar** `else`. Saat `siswa` kosong, cabang `else` tidak jalan, jadi nama itu tidak pernah dibuat.

**Pelajaran:**

- Python tidak punya block scope, jadi variabel dari dalam `if` **bisa** dipakai di luar.
- Tapi hanya kalau baris assignment-nya benar-benar **dieksekusi**.
- Scope menjawab "di mana nama boleh dipakai". Execution path menjawab "apakah nama pernah dibuat".

**Perbaikan yang dipilih:** memindahkan blok ringkasan ke dalam cabang yang menjamin datanya ada, bukan menambal dengan inisialisasi global. Ini membuat state tidak valid menjadi mustahil, bukan sekadar dicegah.

---

## Hasil uji batas

| Kasus | Bagian A | Bagian B |
|---|---|---|
| Data asli | benar (`None`, `0`, `55` tepat) | siswa pertama gagal: Ayu |
| `[]` | "Tidak ada data" | "Tidak ada data", tidak crash |
| Satu siswa lulus | benar | "Semuanya lulus." |
| Semua lulus | benar | "Semuanya lulus." |
| Semua `None` | semua "belum dinilai" | "Belum ada siswa yang dinilai." |

Sebelum perbaikan, kasus `[]` dan semua `None` menghasilkan "Semuanya lulus." yang **salah secara makna** dan tidak memicu error. Ini contoh program yang berbohong dengan yakin.

---

## Hal yang sudah dipahami

- `range(a, b)` eksklusif di batas atas.
- `if nilai:` salah kalau `0` adalah nilai sah, pakai `is None`.
- `while` butuh perubahan kondisi di setiap jalur yang tidak `break`.
- Mutasi list saat di-loop bisa melewatkan item.
- Tiga keadaan berbeda butuh tiga pertanyaan berbeda, bukan satu flag.

## Pertanyaan terbuka

- Kapan `for` lebih baik dari `while`, dan sebaliknya? (dijawab di README 1.3 bagian 4)
- Berapa biaya sebenarnya satu iterasi Python? (diukur di Phase 9)
