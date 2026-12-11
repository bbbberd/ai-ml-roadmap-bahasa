# Catatan: 1.4 Functions

> Ditulis ulang oleh mentor dari log sesi. Silakan koreksi dan tambah sendiri.

---

## Yang dikerjakan

1. `nilai.py` (dari 1.3) di-refactor menjadi fungsi murni.
2. Empat kasus batas diuji dalam satu kali jalan, bukan dengan mengedit data manual.
3. Jebakan default mutable dibuktikan dengan `id()`.

## Struktur akhir `nilai_fungsi.py`

| Fungsi | Peran |
|---|---|
| `hitung_status(nilai, batas)` | aturan lulus / tidak lulus / belum dinilai |
| `cari_gagal_pertama(siswa, batas)` | nama siswa gagal pertama, atau `None` |
| `ada_yang_dinilai(siswa)` | apakah ada minimal satu nilai bukan `None` |
| `ringkas(siswa, batas)` | satu kalimat ringkasan, empat kemungkinan |

Pencetakan hanya ada di driver. Fungsi logika tidak mencetak.

## Temuan sendiri: `any` + generator expression

```python
any(nilai is not None for _, nilai in siswa)
```

- `(expr for x in data)` adalah generator expression: menghasilkan nilai satu per satu, tidak membuat list.
- `any` berhenti pada temuan pertama yang truthy, jadi lebih murah daripada loop penuh.
- Ini short-circuit, konsep yang sama dengan `and` / `or` di 1.3.

Catatan proses: `any` dipakai sebelum diajarkan. Ke depan, setiap konstruksi yang dibutuhkan latihan harus muncul di bagian materi lebih dulu.

## Perbaikan yang diminta dan hasilnya

| Masalah | Perbaikan |
|---|---|
| Aturan lulus ditulis dua kali (`>= batas` dan `< batas`) | `cari_gagal_pertama` sekarang memanggil `hitung_status` |
| Angka `60` tertulis di dua signature | konstanta `BATAS_LULUS_DEFAULT` |
| `batas` tidak mengalir ke jalur cetak | `batas_uji` diteruskan ke detail dan ringkasan |
| Tidak ada docstring | docstring ditambahkan, termasuk arti `None` |

Bukti konsistensi: kasus batas 85 menampilkan Berd "tidak lulus" di detail dan di ringkasan, tanpa perbedaan.

## Jebakan default mutable

| Versi | Hasil | `id` |
|---|---|---|
| `def f(nama, daftar=[])` | panggilan kedua membawa data panggilan pertama | sama di kedua panggilan |
| `def f(nama, daftar=None)` | tiap panggilan mulai bersih | berbeda |

Sebab: default dievaluasi **sekali** saat `def` dijalankan, lalu disimpan di `__defaults__` pada object function.

## Yang masih bisa diperbaiki (opsional)

- `batas_uji` ditentukan dari teks label (`"batas 85" in nama_kasus`). Perilaku tes seharusnya ikut di data, bukan ditebak dari nama. Kalau label diganti, tes berubah diam-diam.
- Data "Data asli" ditulis dua kali. Simpan di satu variabel, pakai dua kali dengan `batas` berbeda.
- Satu baris kosong antara fungsi terakhir dan `kasus_uji` (PEP 8 minta dua).

## Pertanyaan terbuka

- Kapan memilih memutasi argument vs mengembalikan salinan? (dibahas di 1.6 OOP dan Phase 9)
- Seberapa mahal pemanggilan fungsi di dalam loop panas? (diukur di Phase 9)
