# Catatan — 1.2 Objects, references & mutability

> Ditulis ulang oleh mentor dari log sesi (prediksi & hasil diambil dari percakapan asli).
> Silakan koreksi/tambah sendiri — ini catatanmu, bukan catatan saya.

---

## Aturan main latihan

**Prediksi dulu, baru jalankan.** Kalau prediksi salah, itu justru bagian paling berharga.

---

## Eksperimen 1: aliasing dasar

**Kode:**

```python
keranjang = ["satu", "dua"]
kedua = keranjang
kedua.append("tiga")
```

| Prediksi | Hasil | Verdict |
|---|---|---|
| `id(keranjang)` == `id(kedua)` | sama | ✅ |
| `keranjang` ikut berubah | `['satu', 'dua', 'tiga']` | ✅ |

**Kesimpulan:** `kedua = keranjang` tidak menyalin list. Dua nama menunjuk object yang sama. Mengubah object lewat satu nama terlihat dari nama lain.

---

## Eksperimen 2: `.copy()` pada list datar

**Kode:**

```python
kedua = keranjang.copy()
kedua.append("empat")
```

| Prediksi | Hasil | Verdict |
|---|---|---|
| `keranjang` tidak berubah | tetap 3 item | ✅ |
| `kedua` bertambah | 4 item | ✅ |

**Kesimpulan:** `.copy()` membuat object list **baru** (shallow). Append pada salinan tidak menyentuh aslinya — karena isinya string (immutable).

---

## Eksperimen 3: `.copy()` pada struktur bersarang (uji shallow copy)

**Kode:**

```python
bersarang = [["satu"], ["dua"]]
ubahan = bersarang.copy()
ubahan[0].append("satu_baru")
```

| Prediksi | Hasil | Verdict |
|---|---|---|
| list asli ikut berubah | `[['satu', 'satu_baru'], ['dua']]` | ✅ |

**Kesimpulan:** shallow copy hanya menyalin struktur **luar**. List dalam masih object yang sama. Kalau butuh benar-benar terpisah: `copy.deepcopy()`.

---

## Eksperimen 4: `+=` vs `+` pada list

**Versi `+=`:**

```python
keranjang_baru = ["satu", "dua"]
kedua_baru = keranjang_baru
kedua_baru += ["lima"]
```

- `keranjang_baru`: `['satu', 'dua', 'lima']`
- `kedua_baru`: `['satu', 'dua', 'lima']`

**Versi `+`:**

```python
keranjang_barulagi = ["satu", "dua"]
kedua_barulagi = keranjang_barulagi
kedua_barulagi = kedua_barulagi + ["enam"]
```

- `keranjang_barulagi`: `['satu', 'dua']` (tidak berubah)
- `kedua_barulagi`: `['satu', 'dua', 'enam']`

**Kesimpulan:**

- `+=` pada `list` → **mutate in place** (`__iadd__`). Semua nama yang menunjuk object itu ikut melihat perubahan.
- `+` pada `list` → **membuat object baru** (`__add__`), lalu nama di-rebind ke object baru.

---

## Eksperimen 5 (gagal, lalu diperbaiki): desain tes yang cacat

**Versi pertama** memakai ulang nama `kedua` yang sudah di-`.copy()` di langkah sebelumnya. Akibatnya `kedua` dan `keranjang` sudah **object berbeda** saat diuji, jadi tes `+=` vs `+` tidak membuktikan apa pun.

**Pelajaran (penting, jangan diulang):**

1. **Tidak terlihat efeknya ≠ tidak terjadi mutasi.** `+=` tetap memutasi; kebetulan tidak ada nama lain yang menunjuk object itu.
2. **Tes yang tidak bisa gagal bukan tes.** Kalau hasilnya sama saja mau kode benar atau salah, desainnya salah.
3. **Satu nama, satu peran.** Jangan pakai ulang nama untuk arti berbeda dalam satu alur — penalaran sendiri jadi kabur.
4. Sebelum menguji aliasing, pastikan **tidak ada `.copy()`** di antara kedua nama.

---

## Eksperimen 6: `dict`

**`+=` tidak didukung:**

```
TypeError: unsupported operand type(s) for +=: 'dict' and 'dict'
```

**Hasil uji:**

| Operasi | Memutasi? | Bukti |
|---|---|---|
| `update({...})` | ya | `kamus` dan alias sama-sama berubah; `id` sama |
| `\|= {...}` | ya | `id` sama, isi berubah |
| `\| {...}` | tidak | `id` **beda** (111232 vs 166528), `kamus` tetap 4 key, hasil punya 5 key |

**Kesimpulan:** pola `+=`/`+` terulang di dict: `update`/`|=` memutasi, `|` membuat object baru. Hasil `|` harus **ditangkap** ke nama lain, kalau tidak hasilnya terbuang.

---

## Error yang pernah saya temui (dan artinya)

| Error | Fase | Penyebab |
|---|---|---|
| `SyntaxError: unterminated string literal` | compile | kutip string tidak ditutup |
| `NameError: name 'prnt' is not defined` | runtime | salah ketik nama fungsi; parser tidak tahu nama apa yang ada di memory |
| `TypeError: can only concatenate str (not "int") to str` | runtime | `+` tidak bisa menggabung `str` dengan `int` → perlu `str(...)` |
| `TypeError: unsupported operand type(s) for +=: 'dict' and 'dict'` | runtime | dict tidak punya `__iadd__` |

---

## Kebiasaan yang mau saya pertahankan

- Memprediksi sebelum menjalankan.
- Menyimpan pesan error asli (bukan hanya "error") di catatan.
- Memperbaiki sampai benar, bukan berhenti di "hampir benar".
- Commit kecil dengan pesan yang jelas.

## Hal yang masih perlu diperbaiki (dari review mentor)

- [ ] Label `print` harus cocok dengan variabel yang dicetak (`"Isi dict_baru:"` mencetak `kamus_kedua`).
- [ ] Ganti nama `ubahan` → sesuatu yang menyatakan peran, misal `salinan_dangkal`.
- [ ] Hapus baris kosong berlebih di akhir file (PEP 8: satu baris kosong di akhir).

## Pertanyaan terbuka

- Kapan sebaiknya memilih mutate in place vs membuat object baru? (dibahas lagi di topik fungsi & performa)
- Bagaimana aliasing berperilaku saat object dilewatkan ke fungsi? (topik 1.3)
- Kenapa `copy.deepcopy()` mahal, dan seberapa mahal? (nanti di phase performance)

---

## Berikutnya

Topik 1.3 — control flow & functions (`if`, `for`, `while`, `def`, scope, dan jebakan default argument mutable).
