# Topik 1.1: Apa yang terjadi saat program Python dijalankan

**Navigasi:** [<< Previous: Roadmap](../../README.md) | [Daftar isi](../../README.md) | [Next: 1.2 Names & objects >>](../1.2-variabel/README.md)

**Tujuan:** paham bahwa yang menjalankan kodemu adalah interpreter, bukan file `.py` itu sendiri.

**Prasyarat:** tidak ada.
**Kode latihan:** [`profil.py`](./profil.py), [`greet.cpp`](./greet.cpp) · **Catatan:** [`catatan.md`](./catatan.md)

---

## 1. Kenapa ini ada

CPU hanya paham angka biner. Kamu menulis teks. Karena itu selalu ada penerjemah di tengah.

```
teks yang kamu tulis         penerjemah          CPU
+------------------+       +------------+      +-------------+
| print("halo")    | --->  |  CPython   | ---> | instruksi   |
| (mudah dibaca)   |       |            |      | mesin (0/1) |
+------------------+       +------------+      +-------------+
```

Tanpa lapisan ini, kamu harus menulis instruksi biner dengan tangan. Tidak realistis.

**Analogi 2 kalimat:** source code itu resep, interpreter itu koki yang membacanya. CPU adalah dapur yang hanya mengerti perintah koki, bukan tulisan resep.

---

## 2. Istilah inti

| Istilah | Arti singkat |
|---|---|
| **Source code** | Teks instruksi yang kamu tulis (`.py`, `.cpp`) |
| **Instruction** | Perintah paling kecil yang dipahami CPU, misalnya "tambahkan dua angka" |
| **Machine code** | Instruksi biner yang langsung dimengerti CPU |
| **Binary** | Representasi angka dengan hanya 0 dan 1 |
| **Bytecode** | Instruksi tingkat menengah, bukan machine code, dipakai VM Python |
| **Compiler** | Menerjemahkan source ke machine code **sebelum** program jalan |
| **Interpreter** | Membaca source dan menjalankannya **saat itu** |
| **VM (Python)** | Program yang mengeksekusi bytecode. Bukan VirtualBox |
| **Process** | Program yang sedang berjalan, punya ruang memori sendiri |
| **RAM** | Memori cepat dan sementara untuk data yang sedang dipakai |
| **CPU** | Chip yang mengeksekusi instruksi |
| **Terminal / shell** | Layar teks untuk memberi perintah ke OS (`bash` di WSL) |

---

## 3. Dua model: compiled vs Python

### Compiled (contoh: C, C++)

```
hello.cpp --[g++ / compiler]--> hello (machine code) --[OS]--> RAM --> CPU
   teks           terjemahan          file binary        dimuat   eksekusi
```

1. Kamu tulis `.cpp`.
2. Compiler cek aturan bahasa, lalu hasilkan executable.
3. Executable dijalankan langsung oleh CPU. Tidak ada VM.

### Python (CPython)

```
hello.py --[python3]--> bytecode --[VM CPython]--> panggil machine code runtime --> CPU
   teks                  tingkat menengah            langkah demi langkah
```

1. Kamu tulis `.py`.
2. `python3 hello.py` menjalankan interpreter sebagai process.
3. CPython mengubah source jadi **bytecode**. Kadang disimpan sebagai `.pyc` agar tidak diulang.
4. **VM** CPython mengeksekusi bytecode baris demi baris.
5. VM memanggil machine code asli di CPU.

**Kenapa Python terasa lebih lambat?** Setiap operasi melewati VM, pengecekan tipe saat runtime, dan manajemen memori otomatis. C++ yang sudah jadi machine code tidak punya lapisan itu. Nanti di Phase 9 kita ukur, bukan menebak.

---

## 4. Di mana data disimpan

```
DISK (permanen)          RAM (sementara)           CPU
+----------------+      +------------------+      +-------------+
| file .py       | ---> | process: kode,   | <--> | ambil,      |
| file .pyc      |      | variabel, list   |      | proses,     |
+----------------+      +------------------+      | tulis balik |
                                                  +-------------+
```

- Disk menyimpan. RAM menampung yang sedang dipakai. CPU mengerjakan.
- Program selesai atau listrik mati, isi RAM untuk program itu hilang.

---

## 5. Contoh baris per baris

File `greet.py`:

```python
name = "Berd"
message = "Halo, " + name
print(message)
```

```
nama            object di RAM
name     ---->  "Berd"
message  ---->  "Halo, Berd"
```

| Baris | Yang terjadi |
|---|---|
| `name = "Berd"` | **Assignment**: buat object string `"Berd"`, ikat nama `name` ke object itu |
| `message = "Halo, " + name` | `+` pada string = **concatenation** (penggabungan). Hasilnya object baru `"Halo, Berd"` |
| `print(message)` | **Function** `print` menerima **argument** `message`, menulis teks ke terminal |

Jalankan:

```bash
python3 greet.py
```

Urutan: shell terima perintah -> OS jalankan `python3` -> CPython baca `greet.py` -> bytecode -> VM eksekusi baris 1, 2, 3 -> terminal menampilkan `Halo, Berd` -> process selesai, memori dibebaskan.

Kalau salah ketik, misalnya `pritn(message)`, Python berhenti dengan **error message**. Error bukan hukuman, itu informasi. Baca baris terakhir dulu, lalu nomor barisnya.

> **Koreksi penting:** analogi "variabel = kotak berlabel" **salah untuk Python**. Di Python, nama adalah label yang menunjuk object, bukan kotak berisi nilai. Analogi kotak benar untuk C++. Lihat [Topik 1.2](../1.2-variabel/README.md).

---

## 6. Kontras singkat dengan C++

```cpp
#include <iostream>
#include <string>
int main() {
    std::string name = "Berd";
    std::cout << "Halo, " << name << std::endl;
    return 0;
}
```

| Bagian | Arti |
|---|---|
| `#include <...>` | minta compiler menyertakan fasilitas (IO, string) |
| `int main()` | titik masuk program |
| `std::string name = "Berd";` | variabel dengan **type** eksplisit |
| `std::cout << ...` | kirim teks ke output |
| `return 0;` | lapor ke OS: selesai sukses |

```bash
g++ greet.cpp -o greet
./greet
```

Tidak ada VM Python di tengah. Ini pintu masuk ke dunia performance nanti.

---

## 7. Jebakan dan biaya

| Jebakan pemula | Kenyataan |
|---|---|
| "File `.py` jalan sendiri" | Yang jalan adalah interpreter Python |
| "Simpan file = jalankan file" | Menyimpan hanya mengubah teks di disk |
| Panik saat error | Error message adalah petunjuk, bukan hukuman |
| `python` beda versi | Cek `python3 --version`, nanti penting saat venv |

| Biaya | Konsekuensi |
|---|---|
| **Latency** | Python lebih lambat per operasi karena VM dan runtime checks |
| **Memory** | Object Python punya header, lebih besar dari tipe primitif C++ |
| **Waktu developer** | Python jauh lebih cepat ditulis dan dibaca |
| **Uang** | Lokal gratis. Biaya muncul saat pakai API, cloud, atau GPU |

Trade-off besarnya: **Python menghemat waktu manusia, C++ menghemat waktu mesin**. Pilihan yang baik diukur, bukan ditebak.

---

## 8. Yang wajib diingat

1. File `.py` bukan program yang jalan sendiri. Interpreter yang jalan.
2. Menyimpan file tidak sama dengan menjalankan file.
3. Baca error dari baris terakhir, lalu nomor barisnya.
4. Disk permanen, RAM sementara.
5. Di WSL, simpan project di `/home/...`, bukan `/mnt/c/...` (lebih lambat).

---

## 9. Latihan (opsional)

Tujuan: melihat siklus hidup satu program dengan tangan sendiri.

1. Buat folder `~/belajar/minggu1`.
2. Tulis `profil.py` sendiri (tanpa menyalin): simpan nama, kota, dan satu angka; gabungkan jadi satu kalimat; tampilkan.
3. Jalankan `python3 profil.py`.
4. Rusak sengaja dua kali: salah ketik `print` jadi `prnt`, lalu hapus satu tanda kutip. Catat pesan error persisnya di [catatan.md](./catatan.md).
5. Kembalikan ke versi benar.

Hint: `mkdir -p ~/belajar/minggu1`, editor `nano`, cek `python3 --version`. Untuk menggabungkan teks dengan angka, kamu perlu mengubah angka jadi teks dulu. Cari di dokumentasi Python.

---

## 10. Checklist

- [ ] Bisa menjelaskan beda source code, bytecode, machine code.
- [ ] Bisa menjelaskan kenapa Python butuh interpreter dan C++ butuh compiler.
- [ ] Bisa membaca error message dan menunjuk baris bermasalah.

---

## 11. Referensi resmi

- <https://docs.python.org/3/tutorial/interpreter.html>
- <https://docs.python.org/3/glossary.html#term-bytecode>
- <https://docs.python.org/3/reference/executionmodel.html>

---

**Navigasi:** [<< Previous: Roadmap](../../README.md) | [Daftar isi](../../README.md) | [Next: 1.2 Names & objects >>](../1.2-variabel/README.md)
