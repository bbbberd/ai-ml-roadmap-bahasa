# ROADMAP

| Phase | Minggu | ≈ Bulan |
| --- | --- | --- |
| 1 Python & SE | 1–7 | 1–1,5 |
| 2 Backend & data | 8–13 | 1,5–3 |
| 3 Data skills | 14–16 | 3 |
| 4 ML fundamentals | 17–23 | 3,5–5 |
| 5 Deep learning | 24–30 | 5–6,5 |
| 6 LLM apps | 31–38 | 6,5–8 |
| 7 Evaluation & quality | 39–41 | 8–9 |
| 8 MLOps | 42–47 | 9–10,5 |
| 9 Performance + C++ | 48–55 | 10,5–12 |
| 10–12 Pro + spesialisasi + hiring | 56–68 | 12–16 |

Target realistis: mulai melamar serius di **bulan ~12–13**, saat portfolio utama (RAG + eval, service ter-deploy dengan monitoring, satu C++ extension ber-benchmark) sudah jadi. Interview skill diasah paralel dari bulan ~10.

---

## Daftar isi

### Phase 1 — Python & Software Engineering

| No | Topik | Materi | Kode |
| --- | --- | --- | --- |
| 1.1 | Apa yang terjadi saat program Python dijalankan | [README](./1-python-se/1.1-pendahuluan/README.md) | [`profil.py`](./1-python-se/1.1-pendahuluan/profil.py), [`greet.cpp`](./1-python-se/1.1-pendahuluan/greet.cpp) |
| 1.2 | Variabel, objects, references, mutability, `dict` | [README](./1-python-se/1.2-variabel/README.md) | [`alias.py`](./1-python-se/1.2-variabel/alias.py) |

<!-- Tambahkan baris baru di sini setiap topik selesai. -->

---

## Konvensi struktur repo

```
.
├── README.md                  <- daftar isi & roadmap (file ini)
├── 1-python-se/               <- satu folder per phase
│   ├── 1.1-pendahuluan/       <- satu folder per topik: <phase>.<topik>-<slug>
│   │   ├── README.md          <- materi + latihan + referensi (ditulis mentor)
│   │   ├── catatan.md         <- catatan pribadi: prediksi, error, temuan
│   │   └── *.py / *.cpp       <- kode latihan
│   └── 1.2-variabel/
└── .gitignore
```

Aturan:

1. **Satu topik = satu folder.** Nama: `<phase>.<topik>-<slug>`, misal `1.3-fungsi`.
2. **`README.md`** = materi yang bisa dibaca ulang kapan pun (teori, contoh, latihan, referensi resmi, glossary). Ditulis oleh mentor.
3. **`catatan.md`** = catatan pribadi: prediksi sebelum menjalankan kode, error yang ditemui beserta pesan aslinya, temuan, pertanyaan yang belum terjawab. Ditulis sendiri.
4. **Kode latihan** diletakkan di folder topik yang sama. Jangan campur kode dari topik berbeda dalam satu file.
5. **Daftar isi di README root** diperbarui setiap topik selesai.
6. **Commit kecil dan sering**, dengan pesan yang menjelaskan *apa yang berubah dan kenapa*.
7. **Binary hasil compile tidak di-commit** (lihat `.gitignore`).

---

## Status belajar

- [x] 1.1 Pendahuluan — bagaimana program dijalankan
- [x] 1.2 Variabel & objects — nama, reference, mutability, `dict`
- [ ] 1.3 Control flow & functions
- [ ] 1.4 Struktur data (list, tuple, set, dict lanjutan)
- [ ] 1.5 Error handling
- [ ] 1.6 OOP
- [ ] 1.7 Testing & Git workflow
- [ ] 1.8 Command line & environment (venv, pip, package)

---

## Aturan belajar (diringkas)

- **Tanpa AI code generator / autocomplete** selama belajar. Boleh pakai dokumentasi, error message, dan bertanya.
- **Prediksi dulu, baru jalankan.** Kalau prediksi salah, itu materi paling berharga.
- **Tes yang tidak bisa gagal bukan tes.**
- **Ukur, jangan menebak** — untuk klaim performa.
- Satu topik selesai = paham + latihan selesai + catatan ditulis + commit.
