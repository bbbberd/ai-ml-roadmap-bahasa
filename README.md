# ROADMAP

| Phase | Minggu | Bulan |
| --- | --- | --- |
| 1 Python & SE | 1-7 | 1-1,5 |
| 2 Backend & data | 8-13 | 1,5-3 |
| 3 Data skills | 14-16 | 3 |
| 4 ML fundamentals | 17-23 | 3,5-5 |
| 5 Deep learning | 24-30 | 5-6,5 |
| 6 LLM apps | 31-38 | 6,5-8 |
| 7 Evaluation & quality | 39-41 | 8-9 |
| 8 MLOps | 42-47 | 9-10,5 |
| 9 Performance + C++ | 48-55 | 10,5-12 |
| 10-12 Pro + spesialisasi + hiring | 56-68 | 12-16 |

Target realistis: mulai melamar serius di bulan 12-13, saat portfolio utama (RAG + eval, service ter-deploy dengan monitoring, satu C++ extension ber-benchmark) sudah jadi. Interview skill diasah paralel dari bulan 10.

---

## Daftar isi

### Phase 1: Python & Software Engineering

| No | Topik | Materi | Kode |
| --- | --- | --- | --- |
| 1.1 | Apa yang terjadi saat program Python dijalankan | [README](./1-python-se/1.1-pendahuluan/README.md) | [`profil.py`](./1-python-se/1.1-pendahuluan/profil.py), [`greet.cpp`](./1-python-se/1.1-pendahuluan/greet.cpp) |
| 1.2 | Variabel, objects, references, mutability, `dict` | [README](./1-python-se/1.2-variabel/README.md) | [`alias.py`](./1-python-se/1.2-variabel/alias.py) |
| 1.3 | Control flow | [README](./1-python-se/1.3-kontrol-alur/README.md) | [`nilai.py`](./1-python-se/1.3-kontrol-alur/nilai.py) |
| 1.4 | Functions | [README](./1-python-se/1.4-fungsi/README.md) | [`nilai_fungsi.py`](./1-python-se/1.4-fungsi/nilai_fungsi.py), [`default_arg.py`](./1-python-se/1.4-fungsi/default_arg.py) |

---

## Konvensi struktur repo

```
.
├── README.md                  <- daftar isi & roadmap (file ini)
├── 1-python-se/               <- satu folder per phase
│   ├── 1.1-pendahuluan/       <- satu folder per topik: <phase>.<topik>-<slug>
│   │   ├── README.md          <- materi: sintaks, contoh, biaya, latihan opsional
│   │   ├── catatan.md         <- catatan pribadi: prediksi, error, temuan
│   │   └── *.py / *.cpp       <- kode latihan
│   ├── 1.2-variabel/
│   ├── 1.3-kontrol-alur/
│   └── 1.4-fungsi/
└── .gitignore
```

Aturan:

1. **Satu topik, satu folder.** Nama: `<phase>.<topik>-<slug>`.
2. **`README.md`** berisi urutan: kenapa ini ada (singkat), referensi sintaks, contoh beranotasi, cara lain dan biayanya, jebakan, latihan opsional, checklist, referensi resmi.
3. **Materi mendahului latihan.** Setiap konstruksi yang dipakai di latihan harus sudah diajarkan di README.
4. **`catatan.md`** berisi pengalaman nyata: prediksi sebelum menjalankan, pesan error asli, temuan.
5. **Contoh kode wajib diketik dan dijalankan.** Latihan besar sifatnya opsional, tanpa deadline, tanpa gating.
6. **Daftar isi di README root** diperbarui setiap topik selesai.
7. **Commit kecil dan sering.**
8. **Binary hasil compile tidak di-commit.**
9. **Teks tanpa em-dash.** Pakai koma, titik dua, atau tanda hubung biasa.

---

## Status belajar

- [x] 1.1 Pendahuluan: bagaimana program dijalankan
- [x] 1.2 Variabel & objects: nama, reference, mutability, `dict`
- [x] 1.3 Control flow: `if`, `for`, `while`, truthiness
- [x] 1.4 Functions: `def`, `return`, scope, default argument
- [ ] 1.5 Struktur data: list, tuple, set, dict lanjutan
- [ ] 1.6 Error handling
- [ ] 1.7 OOP
- [ ] 1.8 Testing & Git workflow
- [ ] 1.9 Command line & environment: venv, pip, packaging

---

## Aturan belajar

- Tanpa AI code generator atau autocomplete selama belajar.
- Prediksi dulu, baru jalankan. Prediksi yang salah adalah materi paling berharga.
- Tes yang tidak bisa gagal bukan tes.
- Ukur, jangan menebak, untuk klaim performa.
- Satu topik selesai = paham, contoh diketik, catatan ditulis, commit.
