# Topik 1.10: Command line & environment

**Navigasi:** [<< Previous: 1.9 Git workflow](../1.9-git-workflow/README.md) | [Daftar isi](../../README.md) | Next: 1.11 Venv, pip, packaging (belum ditulis)

**Tujuan:** memakai terminal untuk berpindah folder, mengelola file, membaca environment, dan menjalankan Python tanpa menebak.

**Prasyarat:** Topik 1.9 Git workflow.
**Tool:** `bash`, Python 3.13.5.
**Latihan:** folder scratch, misalnya `~/latihan-cli`, bukan repo utama.

Topik ini tentang command line dan environment. `venv`, `pip`, dan packaging dibahas di 1.11.

---

## 1. Terminal, shell, command line

| Istilah | Arti |
|---|---|
| **Terminal** | aplikasi atau jendela tempat kamu mengetik perintah |
| **Shell** | program yang membaca dan menjalankan perintah, di sini `bash` |
| **Command line** | antarmuka teks untuk memberi perintah ke komputer |
| **Prompt** | teks sebelum kursor, tanda shell siap menerima perintah |

```
kamu -> terminal -> shell (bash) -> program
                         |
                         +-> filesystem
                         +-> environment
                         +-> proses
```

Prompt biasanya terlihat seperti ini:

```
berd@host:~/proyek$
```

| Bagian | Arti |
|---|---|
| `berd` | nama user |
| `host` | nama komputer |
| `~/proyek` | folder saat ini |
| `$` | shell siap menerima perintah |

`$` adalah prompt, bukan bagian yang kamu ketik. Kalau prompt memakai `#`, biasanya kamu sedang menjadi user `root`.

---

## 2. Path dan navigasi

**Directory** adalah folder. **Path** adalah alamat file atau folder.

| Path | Arti |
|---|---|
| `/` | root directory, awal seluruh filesystem |
| `/home/berd` | absolute path, dimulai dari `/` |
| `latihan-cli` | relative path, dimulai dari folder saat ini |
| `.` | folder saat ini |
| `..` | folder induk |
| `~` | home directory user |

Perintah dasar:

| Perintah | Arti |
|---|---|
| `pwd` | print working directory, tampilkan folder saat ini |
| `ls` | list, tampilkan isi folder |
| `ls -l` | tampilkan detail |
| `ls -a` | tampilkan file hidden, nama diawali `.` |
| `ls -la` | detail termasuk hidden |
| `cd folder` | change directory, pindah folder |
| `cd ..` | naik satu folder |
| `cd ~` | kembali ke home |
| `cd -` | kembali ke folder sebelumnya |
| `cd` | tanpa argumen, kembali ke home |

Contoh:

```bash
$ pwd
/home/berd

$ mkdir latihan-cli
$ cd latihan-cli
$ pwd
/home/berd/latihan-cli

$ cd ..
$ pwd
/home/berd
```

`mkdir` adalah make directory. Kalau nama folder mengandung spasi, pakai quote:

```bash
$ mkdir "folder dengan spasi"
$ cd "folder dengan spasi"
```

Tanpa quote, shell menganggapnya tiga argumen terpisah.

---

## 3. File dan folder

| Perintah | Arti |
|---|---|
| `touch file.txt` | buat file kosong, atau update waktu modifikasi |
| `mkdir folder` | buat folder |
| `mkdir -p a/b/c` | buat folder beserta parent yang belum ada |
| `cp sumber tujuan` | copy file |
| `cp -r folder tujuan` | copy folder recursively |
| `mv sumber tujuan` | move atau rename |
| `rm file` | hapus file |
| `rm -r folder` | hapus folder dan isinya |
| `cat file` | tampilkan isi file |
| `head -n 3 file` | tampilkan 3 baris pertama |
| `tail -n 3 file` | tampilkan 3 baris terakhir |
| `wc -l file` | count lines, hitung jumlah baris |
| `less file` | baca file panjang, `q` untuk keluar |

Contoh:

```bash
$ cd ~/latihan-cli

$ touch catatan.txt
$ ls -l
-rw-r--r-- 1 berd berd 0 Dec 13 08:59 catatan.txt
```

Kolom `ls -l`:

| Bagian | Arti |
|---|---|
| `-rw-r--r--` | tipe file dan permission |
| `1` | jumlah link |
| `berd berd` | owner dan group |
| `0` | ukuran dalam byte |
| `Dec 13 08:59` | waktu modifikasi |
| `catatan.txt` | nama file |

Copy dan rename:

```bash
$ cp catatan.txt salinan.txt
$ mv salinan.txt arsip.txt
$ ls -1
arsip.txt
catatan.txt
```

`mv` bisa berarti memindahkan file ke folder lain, atau mengganti nama file.

Folder bertingkat:

```bash
$ mkdir -p proyek/data
$ cp catatan.txt proyek/data/
$ ls proyek/data
catatan.txt
```

Hapus:

```bash
$ rm proyek/data/catatan.txt
```

`rm` tidak memakai trash. File langsung hilang. Jangan hapus folder dengan `rm -r` sebelum mengecek isinya.

---

## 4. Struktur command

Bentuk umum:

```
command [option] [argument]
```

Contoh:

```bash
$ ls -l /home/berd
```

| Bagian | Isi |
|---|---|
| command | `ls` |
| option | `-l` |
| argument | `/home/berd` |

Option pendek memakai satu tanda hubung, misalnya `-l`. Option panjang memakai dua, misalnya `--all`. Beberapa option pendek bisa digabung:

```bash
$ ls -la
```

Bantuan:

```bash
$ ls --help
$ man ls
```

`man` membuka manual. Tekan `q` untuk keluar.

### Quote

Quote menjaga spasi dan karakter khusus tetap menjadi satu bagian.

```bash
$ export NAMA="Berd"

$ echo "halo $NAMA"
halo Berd

$ echo 'halo $NAMA'
halo $NAMA
```

| Quote | Arti |
|---|---|
| `"..."` | spasi dilindungi, `$VAR` tetap diganti |
| `'...'` | semua karakter literal, `$VAR` tidak diganti |

### Wildcard

**Wildcard** adalah pola untuk mencocokkan nama file.

| Pola | Arti |
|---|---|
| `*` | nol atau lebih karakter |
| `?` | tepat satu karakter |

```bash
$ ls *.py
halo.py
```

Shell yang mengembangkan `*.py` sebelum perintah dijalankan. Karena itu, cek dulu dengan `ls` sebelum memakai wildcard pada `rm`.

---

## 5. Environment variable dan `PATH`

**Environment variable** adalah nilai bernama yang diwariskan shell ke program anak atau **child process**.

```bash
$ echo "$HOME"
/home/berd

$ echo "$SHELL"
/bin/bash
```

`$HOME` adalah environment variable untuk home directory. Tanda `$` mengambil nilainya.

Lihat semua:

```bash
$ env
```

Contoh penting, `PATH`:

```bash
$ echo "$PATH"
/home/berd/.local/bin:/usr/local/bin:/usr/bin:/bin:...
```

`PATH` adalah daftar folder yang dipisahkan `:`. Saat kamu mengetik `python3`, shell mencari file `python3` di folder-folder itu secara berurutan.

```bash
$ which python3
/usr/bin/python3
```

Diagram:

```
python3
   |
   v
PATH: /home/berd/.local/bin:/usr/local/bin:/usr/bin:/bin
   |
   v
/usr/bin/python3
```

Kalau command tidak ditemukan:

```bash
$ perintah_ajaib
bash: perintah_ajaib: command not found
```

Artinya command tidak ada, salah ketik, atau foldernya tidak ada di `PATH`.

### Shell variable vs environment variable

Ini beda penting:

```bash
$ NAMA="Berd"
$ echo "$NAMA"
Berd

$ python3 -c "import os; print(os.environ.get('NAMA'))"
None
```

`NAMA` hanya shell variable. Program Python tidak mewarisinya.

Setelah `export`, baru menjadi environment variable:

```bash
$ export NAMA
$ python3 -c "import os; print(os.environ.get('NAMA'))"
Berd
```

Hapus:

```bash
$ unset NAMA
$ echo "$NAMA"

```

`export` hanya bertahan di sesi shell itu. Kalau ingin permanen, biasanya ditulis di `~/.bashrc` atau `~/.profile`. Kita belum perlu mengedit file itu sekarang.

---

## 6. Exit status dan rantai command

Setiap command selesai dengan **exit status**, yaitu kode angka.

| Status | Arti |
|---|---|
| `0` | sukses |
| bukan `0` | gagal |

Lihat status terakhir dengan `$?`:

```bash
$ true
$ echo $?
0

$ false
$ echo $?
1
```

Python juga punya exit status:

```bash
$ python3 -c "raise SystemExit(2)"
$ echo $?
2
```

Rantai command:

| Operator | Arti |
|---|---|
| `;` | jalankan command berikutnya, tidak peduli hasil sebelumnya |
| `&&` | jalankan command berikutnya hanya kalau sebelumnya sukses |
| `\|\|` | jalankan command berikutnya hanya kalau sebelumnya gagal |

Contoh:

```bash
$ echo "satu"; echo "dua"
satu
dua

$ false && echo "tidak jalan"; echo "selesai"
selesai

$ false || echo "cadangan"
cadangan
```

Pola berguna:

```bash
$ python3 -m unittest -v && echo "test lulus"
```

Kalau test gagal, `echo` tidak dijalankan.

```bash
$ python3 -m unittest -v || echo "test gagal"
```

Kalau test lulus, `echo` tidak dijalankan.

---

## 7. Redirection dan pipe

Setiap program punya tiga aliran data:

| Stream | Arti | Default |
|---|---|---|
| **stdin** | input | keyboard |
| **stdout** | output normal | terminal |
| **stderr** | output error | terminal |

Redirection memindahkan aliran itu ke file.

| Simbol | Arti |
|---|---|
| `>` | stdout ke file, timpa isi lama |
| `>>` | stdout ke file, tambahkan di akhir |
| `2>` | stderr ke file |
| `2>&1` | stderr digabung ke stdout |
| `<` | file menjadi stdin |
| `\|` | stdout command kiri menjadi stdin command kanan |

Contoh:

```bash
$ echo "baris 1" > output.txt
$ echo "baris 2" >> output.txt
$ cat output.txt
baris 1
baris 2
```

Hitung baris:

```bash
$ wc -l output.txt
2 output.txt

$ wc -l < output.txt
2
```

`<` mengirim isi file ke stdin, bukan sebagai argumen nama file.

Stderr:

```bash
$ python3 -c "import sys; print('error', file=sys.stderr)" 2> error.txt
$ cat error.txt
error
```

Gabung stdout dan stderr:

```bash
$ python3 -c "import sys; print('out'); print('err', file=sys.stderr)" > gabung.txt 2>&1
$ cat gabung.txt
err
out
```

Urutan bisa berbeda karena buffering. Yang penting keduanya masuk ke file.

Urutan redirection penting:

```bash
> file 2>&1    # stdout dan stderr ke file
2>&1 > file    # stderr tetap ke terminal
```

Redirection dievaluasi dari kiri ke kanan. Untuk pemakaian sehari-hari, tulis `> file 2>&1`.

### Pipe

```bash
$ ls -1 | wc -l
4
```

`ls -1` menghasilkan daftar nama, lalu `wc -l` menghitung barisnya. Jumlahnya tergantung isi folder.

Diagram:

```
command 1  --stdout-->  command 2
                          |
                          v
                        stdin
```

Pipe hanya mengalirkan stdout. Kalau ingin stderr ikut, gabungkan dulu:

```bash
$ command 2>&1 | less
```

---

## 8. Menjalankan Python dari command line

Di mesin ini, command yang tersedia adalah `python3`, bukan `python`.

```bash
$ python3 --version
Python 3.13.5

$ python --version
bash: python: command not found
```

Selalu pakai `python3`.

| Perintah | Arti |
|---|---|
| `python3` | buka REPL |
| `python3 file.py` | jalankan script |
| `python3 -c "kode"` | jalankan kode satu baris |
| `python3 -m module` | jalankan module sebagai program |
| `python3 --version` | cek versi |

Contoh script `halo.py`:

```python
print("halo dari script")
```

```bash
$ python3 halo.py
halo dari script
```

Kode langsung:

```bash
$ python3 -c "print(2 + 3)"
5
```

Module:

```bash
$ cd ~/ai-ml-roadmap-bahasa/1-python-se/1.8-testing
$ python3 -m unittest -v
```

`-m` menjalankan module Python sebagai program. Nanti `python3 -m venv` juga memakai bentuk ini.

REPL:

```bash
$ python3
Python 3.13.5 ...
>>> 2 + 3
5
>>> exit()
```

Keluar dari REPL bisa dengan `exit()` atau `Ctrl+D`.

---

## 9. Tips dan keamanan

| Key atau command | Arti |
|---|---|
| `Tab` | melengkapi nama file atau folder |
| `Ctrl+C` | hentikan program yang sedang berjalan |
| `Ctrl+D` | akhiri input, keluar dari REPL |
| `Ctrl+R` | cari command lama di history |
| `Ctrl+L` | bersihkan layar |
| `history` | lihat command lama |
| `clear` | bersihkan layar |
| `exit` | keluar dari shell |

Pesan error umum:

| Pesan | Arti |
|---|---|
| `command not found` | command tidak ada atau tidak ada di `PATH` |
| `No such file or directory` | path salah atau file tidak ada |
| `Permission denied` | tidak punya hak akses |
| `Is a directory` | command untuk file dipakai pada folder |
| `Not a directory` | bagian path bukan folder |

Aturan aman:

- `rm` tidak punya undo. Cek dengan `ls` sebelum menghapus.
- `rm -rf` sangat berbahaya. Jangan jalankan tanpa memahami path-nya.
- `>` menimpa file. Pakai `>>` kalau ingin menambah.
- Jangan menjalankan command dari internet tanpa memahami isinya.
- Kalau ragu, copy file dulu sebelum operasi destruktif.
- Quote path yang mengandung spasi.

## 10. Ringkasan

| Kebutuhan | Command | Catatan |
|---|---|---|
| Tahu posisi | `pwd` | print working directory |
| Lihat isi folder | `ls -la` | detail termasuk file hidden |
| Pindah folder | `cd`, `cd ..`, `cd -` | `cd -` kembali ke folder sebelumnya |
| Buat folder bertingkat | `mkdir -p a/b/c` | parent dibuat otomatis |
| Buat file kosong | `touch file` | atau update waktu modifikasi |
| Salin dan pindah | `cp -r`, `mv` | `mv` juga untuk rename |
| Hapus | `rm`, `rm -r` | tanpa trash, cek dengan `ls` dulu |
| Baca file | `cat`, `head`, `tail`, `less` | `q` untuk keluar dari `less` |
| Hitung baris | `wc -l` | dari nama file atau dari stdin |
| Cek environment | `echo "$HOME"`, `env` | `$` mengambil nilai variable |
| Cari program | `which python3` | dicari lewat `PATH` |
| Cek hasil | `echo $?` | `0` sukses, bukan `0` gagal |
| Rantai command | `&&`, `||`, `;` | `&&` hanya lanjut kalau sukses |
| Tulis output | `>`, `>>`, `2>`, `2>&1` | `>` timpa, `>>` tambah |
| Alirkan data | `|` | stdout kiri menjadi stdin kanan |
| Jalankan Python | `python3 file.py`, `-c`, `-m` | di mesin ini bukan `python` |
| Cari bantuan | `--help`, `man` | `q` untuk keluar dari `man` |

Glossary singkat:

| Istilah | Arti |
|---|---|
| **Terminal** | Jendela tempat mengetik perintah |
| **Shell** | Program yang membaca dan menjalankan perintah, di sini `bash` |
| **Path** | Alamat file atau folder, absolute mulai dari `/`, relative dari folder saat ini |
| **Exit status** | Kode angka hasil command, `0` berarti sukses |
| **stdin** | Aliran input, default keyboard |
| **stdout** | Aliran output normal, default terminal |
| **stderr** | Aliran output error, default terminal |
| **Wildcard** | Pola nama file, `*` untuk nol atau lebih karakter, `?` untuk satu karakter |
| **Quote** | Pembungkus teks supaya spasi tidak dipecah jadi beberapa argument |

Aturan aman: `rm` tidak punya undo, `>` menimpa file, dan quote path yang mengandung spasi.

---

---

## 11. Latihan (opsional)

**Wajib:** ketik dan jalankan contoh di atas di folder scratch `~/latihan-cli`.

**Construct yang dipakai di latihan:**

- `pwd`, `ls`, `cd`, `mkdir`, `touch`, `cp`, `mv`, `rm`, `cat`, `head`, `tail`, `wc`, `less`
- `echo`, `env`, `export`, `unset`, `which`
- `$VAR`, `$?`
- `>`, `>>`, `2>`, `2>&1`, `<`, `|`
- `&&`, `||`, `;`
- `*`, `?`
- `python3`, `python3 file.py`, `python3 -c`, `python3 -m`
- `--help`, `man`
- `Tab`, `Ctrl+C`, `Ctrl+D`, `Ctrl+R`

Semua sudah diajarkan di atas.

**Opsional, tanpa deadline:**

1. Buat folder `~/latihan-cli`, masuk ke dalamnya, lalu jalankan `pwd`.
2. Buat tiga file kosong. Copy satu file, rename hasil copy, lalu hapus satu file.
3. Buat folder bertingkat dengan `mkdir -p`, lalu pindahkan satu file ke dalamnya.
4. Tulis dua baris ke satu file dengan `>` dan `>>`. Tampilkan isinya dengan `cat`.
5. Hitung jumlah baris dengan `wc -l`, lalu tampilkan baris pertama dan terakhir.
6. Buat folder dengan spasi di namanya. Masuk dan keluar memakai quote.
7. Set environment variable `NAMA`, cek di shell, cek di Python, lalu `export` dan cek lagi. Terakhir `unset`.
8. Jalankan `which python3` dan `echo "$PATH"`. Jelaskan kenapa `python3` ditemukan.
9. Jalankan command yang sukses dan command yang gagal. Cek `$?` setelah masing-masing.
10. Coba `false && echo "tidak jalan"` dan `false || echo "cadangan"`.
11. Redirect stdout ke file, redirect stderr ke file lain, lalu gabungkan keduanya dengan `2>&1`.
12. Pakai pipe `ls -1 | wc -l` dan jelaskan aliran datanya.
13. Jalankan script Python dengan `python3 file.py`, lalu kode singkat dengan `python3 -c`.
14. Jalankan test 1.8 dengan `python3 -m unittest -v` dari folder `1.8-testing`.
15. Buat command yang salah ketik, baca pesan errornya, lalu perbaiki.

Tidak perlu dikumpulkan.

---

## 12. Checklist

- [ ] Bisa menjelaskan beda terminal, shell, dan command line.
- [ ] Bisa membaca prompt dan tahu folder saat ini.
- [ ] Bisa membedakan absolute path dan relative path.
- [ ] Bisa memakai `pwd`, `ls`, `cd`, `mkdir`, `touch`, `cp`, `mv`, `rm`.
- [ ] Bisa menjelaskan command, option, argument.
- [ ] Bisa memakai quote dan wildcard dengan aman.
- [ ] Bisa menjelaskan environment variable dan `PATH`.
- [ ] Bisa membedakan shell variable dan environment variable.
- [ ] Bisa membaca exit status dengan `$?`.
- [ ] Bisa memakai `&&`, `||`, dan `;`.
- [ ] Bisa memakai `>`, `>>`, `2>`, `2>&1`, `<`, dan `|`.
- [ ] Bisa menjelaskan stdin, stdout, stderr.
- [ ] Bisa menjalankan Python dengan `python3 file.py`, `-c`, dan `-m`.
- [ ] Bisa memakai `Tab`, `Ctrl+C`, `Ctrl+D`, dan `Ctrl+R`.
- [ ] Bisa menjelaskan kenapa `rm` dan `rm -rf` berbahaya.

---

## 13. Referensi resmi

- Bash manual: <https://www.gnu.org/software/bash/manual/>
- GNU coreutils: <https://www.gnu.org/software/coreutils/manual/>
- Python command line: <https://docs.python.org/3/using/cmdline.html>
- `man bash`, `man ls`, `man python3`
- `ls --help`, `python3 --help`

---

Topik berikutnya: **1.11 Venv, pip, packaging**.

---

**Navigasi:** [<< Previous: 1.9 Git workflow](../1.9-git-workflow/README.md) | [Daftar isi](../../README.md) | Next: 1.11 Venv, pip, packaging (belum ditulis)
