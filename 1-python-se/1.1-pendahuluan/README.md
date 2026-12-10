# Topik 1: Apa yang sebenarnya terjadi saat kamu menjalankan program Python

## Konsepnya (dari nol)

**Program** adalah file teks yang berisi daftar instruksi untuk komputer. Itu saja. File `.py` yang kamu tulis bukan “makhluk hidup”, dia cuma teks, seperti catatan biasa, sampai ada sesuatu yang membacanya dan menjalankannya.

> **Analogi:** bayangkan resep masakan yang ditulis di kertas.

- Kertas + tulisan resep = **source code** (kode sumber: teks instruksi yang ditulis manusia).
- Bahasa resep (Indonesia/Inggris) = **programming language** (bahasa pemrograman: aturan penulisan instruksi).
- Koki yang membaca resep dan benar-benar memasak = sesuatu yang *mengeksekusi* instruksi.
- Dapur (kompor, pisau, bahan) = hardware komputer.

Masalahnya: komputer **tidak mengerti** teks Python. Komputer hanya mengerti instruksi yang sangat sederhana dalam bentuk angka biner. Jadi selalu ada “penerjemah” di tengah.

Istilah-istilah yang akan kepakai:

> **Koreksi dari Topik 2:** analogi "variabel = kotak berlabel" di bawah ini **tidak akurat untuk Python**. Di Python, nama adalah *label* yang menunjuk object, bukan kotak berisi nilai. Analogi "kotak" justru benar untuk C++. Baca [Topik 2](../1.2-variabel/README.md) sebelum memakai analogi ini untuk bernalar.

- **CPU** (*Central Processing Unit*): “otak” komputer, chip yang mengeksekusi instruksi satu per satu (sebenarnya sangat cepat dan bisa banyak trik, tapi intinya: eksekusi instruksi).
- **Instruction** (instruksi): perintah paling kecil yang CPU pahami, misalnya “tambahkan dua angka ini”, “salin nilai ini”.
- **Machine code**: instruksi dalam bentuk yang CPU langsung mengerti.
- **Binary** (*biner*): representasi angka pakai hanya 0 dan 1. Semua data di komputer akhirnya jadi biner.
- **RAM** (*Random Access Memory*, sering disebut “memory”): tempat penyimpanan **sementara** yang cepat, dipakai saat program sedang jalan. Kalau listrik mati / program selesai, isi RAM untuk program itu hilang. (Beda dengan disk/SSD yang menyimpan file secara permanen.)
- **Compiler** (kompilator): program yang menerjemahkan source code menjadi machine code **sebelum** dijalankan, hasilnya file baru (biasanya executable/binary).
- **Interpreter** (interpreter): program yang membaca source code dan menjalankannya langkah demi langkah (dengan bantuan proses penerjemahan internal).
- **Terminal / shell / command line**: layar teks tempat kamu mengetik perintah ke sistem operasi. Di WSL Debian, ini biasanya `bash`.

## Kenapa ini ada? Masalah apa yang dipecahkan?

CPU itu cepat tapi “bodoh” dan sangat spesifik: dia hanya paham machine code. Manusia tidak bisa (dan tidak mau) menulis jutaan instruksi biner tangan. Jadi kita butuh dua hal:

1. Bahasa yang bisa dibaca manusia (Python, C++, dll.) —> supaya kita bisa berpikir.
2. Penerjemah (compiler/interpreter) —> supaya CPU bisa menjalankan apa yang kita maksud.

Tanpa lapisan ini, menulis software modern hampir mustahil. Trade-off-nya: setiap lapisan penerjemahan punya biaya (waktu, memori, perilaku yang kadang “tersembunyi”). Ini nanti penting sekali untuk track performance.

## Cara kerjanya di bawah hood (data flow)

Ada dua model besar. Saya jelaskan keduanya karena kamu akan pakai Python (interpreter) dan C++ (compiler).

### Model A: Compiled (contoh: C, C++)

1. Kamu menulis `program.cpp` (teks).
2. Kamu jalankan **compiler** (misalnya g++).
3. Compiler membaca teks, mengecek aturan bahasa, lalu menghasilkan file **executable** berisi machine code.
4. Kamu jalankan executable itu. CPU langsung mengeksekusi machine code-nya.
5. Saat jalan, program dimuat ke **RAM** sebagai sebuah **process** (*process* = program yang sedang berjalan, punya ruang memori sendiri dan dikelola sistem operasi).

Alur datanya: `source code (teks) -> compiler -> machine code (file binary) -> OS memuat ke RAM -> CPU eksekusi`.

### Model B: Python (CPython, implementasi yang paling umum)

Python sering disebut “interpreted”, tapi yang terjadi sedikit lebih detail:

1. Kamu menulis `hello.py` (teks).
2. Kamu ketik `python hello.py` di terminal.
3. Program bernama `python` (interpreter CPython) mulai jalan sebagai process.
4. CPython membaca source code kamu dan mengubahnya menjadi **bytecode**. *Bytecode* = instruksi tingkat-menengah, bukan machine code CPU, tapi lebih rendah dari teks Python. (Kadang disimpan sebagai .pyc agar tidak diulang.)
5. CPython punya **virtual machine** (VM). *Virtual machine* di sini bukan “komputer virtual” seperti VirtualBox; maksudnya: sebuah program yang bertindak seperti mesin khayalan yang paham bytecode Python.
6. VM CPython mengeksekusi bytecode itu langkah demi langkah, dan VM inilah yang pada akhirnya memanggil instruksi machine code asli di CPU.

Alur datanya: `source code (.py) -> CPython compile ke bytecode -> CPython VM eksekusi bytecode -> CPU menjalankan instruksi machine code dari runtime CPython`.

**Kenapa “lebih lambat” sering terdengar?** Karena ada lapisan ekstra: setiap operasi Python melewati VM, pengecekan tipe saat jalan (*runtime*), dan manajemen memori otomatis. C++ yang sudah jadi machine code tidak punya lapisan ini. Tapi Python jauh lebih cepat untuk ditulis dan dibaca, itu trade-off yang nyata. (Nanti di Phase 9 kita **ukur**, bukan menebak.)

### Di mana memori terlibat (gambaran sederhana)

Saat program jalan:

- Kode/instruksi program ada di RAM.
- Data yang kamu buat (angka, teks, list) juga ada di RAM.
- CPU mengambil instruksi/data dari RAM, memprosesnya, menulis hasil balik ke RAM.

Kamu belum perlu paham detail (stack/heap/register) sekarang. Cukup pegang model ini: **disk menyimpan, RAM menampung yang sedang dipakai, CPU mengerjakan**.

## Contoh konkret (line by line)

### Contoh 1: program Python kecil

Bayangkan file bernama `greet.py` berisi 3 baris ini:

```python
name = "Berd"
message = "Halo, " + name
print(message)
```

Penjelasan baris per baris:

- **Baris 1:** `name = "Berd"`
    - `name` adalah **variable** (variabel): nama yang kamu pakai untuk menunjuk ke sebuah nilai di memori. Anggap seperti label di kotak.
    - `=` di sini adalah **assignment** (penugasan), artinya “simpan nilai di kanan ke nama di kiri”. Ini bukan “sama dengan” matematika (nanti kita bedakan saat math spine).
    - `"Berd"` adalah **string** (teks), ditandai tanda kutip.
    - Efeknya: di RAM ada objek teks `"Berd"`, dan nama `name` menunjuk ke sana.

- **Baris 2:** `message = "Halo, " + name`
    - `"Halo, "` string lain.
    - `+` untuk string artinya **concatenation** (penggabungan teks).
    - Python mengambil nilai yang ditunjuk `name` (`"Berd"`), menggabungkannya dengan `"Halo, "`, menghasilkan `"Halo, Berd`.
    - Hasil itu disimpan dengan nama `message`.
- **Baris 3:** `print(message)`
    - `print(...)` adalah **function** (fungsi): blok perintah yang bisa dipanggil. `print` adalah fungsi bawaan Python untuk menampilkan output.
    - `message` di dalam kurung adalah **argument** (argumen): nilai yang kamu berikan ke fungsi.
    - Efeknya: teks `Halo, Berd` dikirim ke terminal (standard output).

Apa yang terjadi saat kamu jalankan:

```python
python3 greet.py
```

Urutannya: shell menerima perintah → OS menjalankan `python3` → CPython baca `greet.py` → ubah ke bytecode → VM eksekusi baris 1, lalu baris 2, lalu baris 3 → terminal menampilkan `Halo, Berd` → process selesai, memori program dibebaskan.

Satu hal penting: kalau kamu salah ketik, misalnya `pritn(message)`, Python tidak bisa menebak maksudmu. Dia akan berhenti dengan **error message** (pesan kesalahan). Error itu bukan hukuman, itu informasi. Belajar membaca error adalah skill inti.

### Contoh 2: kontras kecil dengan C++ (generic, hanya untuk mental model)

File `greet.cpp` (konsep sama, bahasa beda):

```cpp
#include <iostream>
#include <string>
int main() {
    std::string name = "Berd";
    std::cout << "Halo, " << name << std::endl;
    return 0;
}
```

Line by line (ringkas, jangan hafal):
- `#include <iostream>` / `<string>`: minta compiler menyertakan fasilitas input/output dan teks.
- `int main() { ... }`: titik masuk program. CPU mulai dari `main`.
- `std::string name = "Berd";`: buat variabel `name` bertipe string. Di C++ kamu menyatakan **type** (tipe data) secara eksplisit.
- `std::cout << ...`: kirim teks ke output.
- `return 0;`: laporkan ke OS “program selesai sukses”.

Cara jalannya **beda**:

```bash
g++ greet.cpp -o greet
./greet
```

Baris pertama: compiler menerjemahkan source code jadi executable bernama `greet`. Baris kedua: menjalankan executable itu langsung. Tidak ada VM Python di tengah. Ini yang nanti jadi pintu masuk ke dunia performance.

(Jangan khawatir kalau C++ terlihat “ribet”. Itu memang trade-off: lebih banyak kontrol, lebih banyak yang harus kamu tulis.)

## Implikasi praktis (kapan gagal, cara evaluasi, biaya)

**Kapan ini “gagal” / bikin bingung pemula:**

- Mengira file `.py` adalah program yang “jalan sendiri”. Bukan, yang jalan adalah interpreter Python.
- Bingung antara “menyimpan file” dan “menjalankan file”. Menyimpan hanya mengubah teks di disk.
- Tidak membaca error message, langsung panik atau menebak. (Kebiasaan buruk yang mahal.)
- Mencampur environment: menjalankan `python` yang berbeda dari yang kamu kira (nanti penting saat virtual environment).

**Cara mengevaluasi pemahamanmu sendiri (bukan tes dari saya):**

- Kamu bisa menjelaskan, dengan kata-katamu sendiri, perbedaan “source code”, “bytecode”, dan “machine code”.
- Kamu bisa memprediksi apa yang terjadi kalau kamu ubah satu baris lalu jalankan lagi.
- Kamu bisa membaca error message dan menunjuk baris mana yang bermasalah.

**Biaya/konsekuensi nyata:**

- **Compute/latency**: Python lebih lambat per operasi daripada C++ compiled karena lapisan VM + runtime checks. Untuk banyak aplikasi web/AI glue code ini tidak masalah; untuk loop berat, ini masalah. (Nanti kita ukur.)
- **Memory**: runtime Python punya overhead (objek Python membawa metadata). Relevan saat data besar.
- **Waktu developer vs waktu mesin**: Python hemat waktu manusia, kadang boros waktu mesin. Keputusan engineering yang baik adalah tahu kapan trade-off ini worth it.
- **Uang**: tidak ada biaya untuk menjalankan Python lokal. Biaya muncul nanti saat pakai API model, cloud, atau GPU sewaan.

# Rangkuman dan glossary

## Definisi inti

| Istilah | Arti singkat |
| --- | --- |
| Source code | Teks instruksi yang ditulis manusia (`.py`, `.cpp`) |
| Machine code | Instruksi biner yang langsung dimengerti CPU |
| Bytecode | Instruksi tingkat-menengah (bukan machine code), dipakai VM Python |
| Compiler | Menerjemahkan source → machine code **sebelum** jalan; hasil = executable |
| Interpreter | Membaca source dan menjalankannya **saat itu** (via bytecode + VM) |
| VM (Python) | Program yang mengeksekusi bytecode; bukan VirtualBox | 
| Process | Program yang sedang berjalan, punya ruang memori sendiri |
| CPU | Chip yang mengeksekusi instruksi |
| RAM | Memori cepat & sementara untuk data yang sedang dipakai |
| Variable | Nama yang menunjuk ke nilai di memori |
| Function | Blok perintah yang bisa dipanggil; input = argument |
| Terminal/shell | Layar teks untuk memberi perintah ke OS (`bash` di WSL) |

**Dua alur**

- **Compiled (C/C++):** `source → compiler → executable (machine code) → OS load ke RAM → CPU eksekusi`
- **Python (CPython):** `source .py → CPython compile → bytecode → VM eksekusi → CPU`

## Perbedaan kunci Python vs C++

| Aspek | Python | C++ |
| --- | --- | --- |
| Terjemahan | saat dijalankan | sebelum dijalankan |
| Tipe data | dicek saat runtime | dinyatakan eksplisit, dicek compile| 
| Memori | otomatis (GC/refcount) | manual (RAII, pointer) |
| Kecepatan tulis | cepat | lebih lambat |
| Kecepatan jalan | lebih lambat per operasi | lebih cepat |
| Cocok untuk | glue code, web, AI app | performance, sistem, inference |

**Yang wajib diingat**
1. File `.py` bukan program yang jalan sendiri, yang jalan adalah interpreter.
2. Menyimpan file ≠ menjalankan file.
3. Error message = informasi, bukan hukuman. Selalu baca baris terakhir dulu, lalu nomor barisnya.
4. RAM = sementara; disk = permanen.
5. Di WSL, simpan project di `/home/...`, **bukan** `/mnt/c/...` (lebih lambat).

**Trade-off besarnya:** Python menghemat waktu *manusia*, C++ menghemat waktu *mesin*. Engineer yang baik tahu kapan memilih yang mana — dan itu harus **diukur**, bukan ditebak.

# Latihan (tugas)

## Tugas: 

Buat satu file Python dari nol dengan tangan, jalankan, lalu rusak dengan sengaja dan baca error-nya. Ini satu eksperimen: “siklus hidup sebuah program”.

**Langkah:**

1. Di WSL, buat folder kerja, misalnya `~/belajar/minggu1`.
2. Di dalamnya, buat file `profil.py` **tanpa menyalin kode siapa pun**. Isinya (kamu tulis sendiri, sintaks sederhana): simpan nama kamu, kota kamu, dan angka (misalnya jumlah semester) ke tiga variabel berbeda; lalu gabungkan jadi satu kalimat; lalu tampilkan.
3. Jalankan dengan `python3 profil.py`. Pastikan output benar.
4. Sekarang **sengaja rusak** dua kali, satu per satu:
    - salah ketik nama fungsi `print` (misal `prnt`),
    - hapus satu tanda kutip pada sebuah string. Setiap kali, jalankan lagi dan **catat persis** pesan error-nya (baris terakhir + nomor baris yang ditunjuk) ke file [catatan.md](./catatan.md).
5. Kembalikan file ke versi yang benar.

***Hint (bukan jawaban):***

- Bikin folder: `mkdir -p ~/belajar/minggu1`, lalu `cd` ke sana.
- Editor paling sederhana di WSL: `nano nama_file.py` (simpan: Ctrl+O, Enter; keluar: Ctrl+X). Kalau mau VS Code, install ekstensi WSL dan buka lewat `code .`.
- Kalau `python3` tidak ada, cek `python3 --version` dulu.
- Untuk menggabungkan teks dengan angka, kamu mungkin perlu mengubah angka jadi teks dulu — cari di dokumentasi Python (ingat: ini latihan English thread juga). 
