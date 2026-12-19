# Topik 1.9: Git workflow

**Navigasi:** [<< Previous: 1.8 Testing](../1.8-testing/README.md) | [Daftar isi](../../README.md) | [Next: 1.10 Command line & environment >>](../1.10-command-line/README.md)

**Tujuan:** memakai Git sebagai alat kerja harian, bukan hanya `git add` dan `git commit` tanpa arah.

**Prasyarat:** Topik 1.8 Testing.
**Latihan:** repo scratch, bukan repo utama.
**Batas:** Git workflow lokal dan dasar remote. CI/CD bukan di sini.

Testing ada di 1.8. Git workflow ada di 1.9. Command line & environment menjadi 1.10. Venv, pip, packaging menjadi 1.11.

---

## 1. Kenapa Git workflow ada

Git menyimpan snapshot kode dari waktu ke waktu. Snapshot itu disebut **commit**.

```
commit 1 -> commit 2 -> commit 3 -> commit 4
```

Dengan commit yang rapi, kamu bisa:

- tahu apa yang berubah
- kembali ke versi lama
- mencari kapan bug masuk
- bekerja di branch tanpa mengganggu branch utama
- berkolaborasi tanpa saling menimpa

Commit yang berantakan membuat semua itu sulit.

```
commit "update" -> commit "fix" -> commit "final" -> panic
```

Git berbeda dari GitHub.

| Istilah | Arti |
|---|---|
| **Git** | tool version control yang berjalan di komputer kamu |
| **GitHub** | layanan hosting repo Git di internet |
| **Remote** | salinan repo di server, misalnya GitHub |

Git tetap berguna tanpa GitHub. GitHub hanya tempat menyimpan dan berbagi repo.

Git tidak peduli bahasa pemrograman. Dia melacak file dan perubahan teks, jadi workflow ini berlaku juga di proyek C++, JavaScript, atau bahasa lain.

### Git workflow bukan CI/CD

**CI/CD** adalah automation di server untuk menjalankan test, build, dan deploy setelah ada perubahan. Itu lapisan di atas Git dan dibahas nanti.

Yang dibahas di topik ini hanya:

- melihat perubahan
- memilih perubahan yang masuk commit
- menulis commit
- membaca history
- membuat branch
- merge dan conflict
- dasar remote
- `.gitignore`

---

## 2. Istilah inti

| Istilah | Arti |
|---|---|
| **Repository** | folder yang dilacak Git, berisi file dan history |
| **Working directory** | file yang sedang kamu edit di disk |
| **Staging area** | daftar perubahan yang dipilih untuk commit berikutnya |
| **Index** | nama lain staging area |
| **Commit** | snapshot perubahan dengan pesan dan identitas penulis |
| **HEAD** | penunjuk ke commit yang sedang aktif |
| **Branch** | pointer yang bisa bergerak ke commit |
| **Merge** | menggabungkan history dari dua branch |
| **Conflict** | dua sisi mengubah bagian yang sama sehingga Git tidak bisa memilih otomatis |
| **Remote** | repo di server yang terhubung dengan repo lokal |
| **origin** | nama default untuk remote |
| **Fast-forward** | merge yang hanya memajukan pointer, tanpa merge commit |
| **Three-way merge** | merge yang membuat merge commit karena kedua branch punya commit baru |
| **Detached HEAD** | HEAD menunjuk langsung ke commit, bukan ke branch |
| **Atomic commit** | satu commit berisi satu perubahan logis |
| **Force push** | push yang menimpa history remote, berbahaya di branch bersama |

---

## 3. Tiga area Git

```
Working directory          Staging area (index)         Repository
file yang kamu edit   ->   git add              ->   git commit
     ^                          |                          |
     |                          |                          |
     +---- git restore ---------+                          |
                                |                          |
                                +---- git restore --staged +
```

| Area | Isi |
|---|---|
| **Working directory** | file yang sedang kamu edit |
| **Staging area** | perubahan yang dipilih untuk commit berikutnya |
| **Repository** | history commit yang sudah tersimpan |

`git status` menunjukkan posisi perubahan di antara tiga area itu.

```
file baru        -> untracked
file diubah      -> modified, belum staged
file di-add      -> staged, siap commit
file di-commit   -> masuk repository
```

Commit tidak otomatis mengambil semua file. Kamu memilih dulu lewat `git add`, lalu menyimpan pilihan itu lewat `git commit`.

---

## 4. Perintah dasar

| Perintah | Arti |
|---|---|
| `git status` | lihat keadaan working directory dan staging |
| `git status --short` | versi ringkas |
| `git diff` | beda working directory vs staging |
| `git diff --staged` | beda staging vs commit terakhir |
| `git add file.py` | pilih file untuk commit |
| `git add .` | pilih semua perubahan, hati-hati |
| `git commit -m "pesan"` | simpan snapshot |
| `git log --oneline` | history ringkas |
| `git log --oneline --graph --decorate` | history dengan branch |
| `git show HEAD` | isi commit terakhir |
| `git restore file.py` | buang perubahan di working directory |
| `git restore --staged file.py` | keluarkan file dari staging |
| `git commit --amend` | perbaiki commit terakhir, lokal saja |

### Kode status singkat

| Kode | Arti |
|---|---|
| `??` | untracked, belum dikenal Git |
| ` M` | modified, belum staged |
| `M ` | modified, sudah staged |
| `A ` | file baru, sudah staged |
| `D ` | file dihapus |
| `UU` | conflict, kedua sisi mengubah bagian yang sama |

Di `git status --short`, ada dua kolom status sebelum nama file. Kolom kiri adalah staging, kolom kanan adalah working directory. Posisi spasi penting.

```
 M file.py   -> berubah di working directory, belum staged
M  file.py   -> sudah staged, siap commit
MM file.py   -> sebagian staged, ada perubahan baru setelahnya
```

---

## 5. Alur harian

```
git status
   |
   v
git diff
   |
   v
git add file
   |
   v
git diff --staged
   |
   v
git commit -m "pesan yang jelas"
   |
   v
git log --oneline
```

Contoh nyata di repo scratch:

```bash
mkdir git-demo
cd git-demo
git init
git config user.name "Demo"
git config user.email "demo@example.com"
```

Buat file `kalkulator.py`:

```python
def tambah(a, b):
    return a + b
```

Cek status:

```bash
$ git status --short
?? kalkulator.py
```

File baru masih **untracked**. `git diff` belum menampilkannya.

```bash
$ git diff
# kosong
```

Pilih file, lalu lihat isi staging:

```bash
$ git add kalkulator.py

$ git diff --staged
diff --git a/kalkulator.py b/kalkulator.py
new file mode 100644
index 0000000..02fb912
--- /dev/null
+++ b/kalkulator.py
@@ -0,0 +1,2 @@
+def tambah(a, b):
+    return a + b
```

Commit:

```bash
$ git commit -m "Tambah fungsi tambah"
$ git log --oneline
9e7c840 Tambah fungsi tambah
```

Ubah file dengan menambah `kurang`:

```python
def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b
```

```bash
$ git status --short
 M kalkulator.py

$ git diff
diff --git a/kalkulator.py b/kalkulator.py
index 02fb912..149e295 100644
--- a/kalkulator.py
+++ b/kalkulator.py
@@ -1,2 +1,6 @@
 def tambah(a, b):
     return a + b
+
+
+def kurang(a, b):
+    return a - b
```

Setelah `git add`, cek ringkasan staging:

```bash
$ git add kalkulator.py

$ git diff --staged --stat
 kalkulator.py | 4 ++++
 1 file changed, 4 insertions(+)
```

Commit:

```bash
$ git commit -m "Tambah fungsi kurang"
$ git log --oneline
b20dc43 Tambah fungsi kurang
9e7c840 Tambah fungsi tambah
```

Hash commit akan berbeda di repo lain. Yang penting adalah urutan dan isi pesannya.

### File baru tidak muncul di `git diff`

Kalau file masih untracked, `git diff` tidak menampilkannya.

```bash
$ git status --short
?? kalkulator.py

$ git diff
# kosong
```

Setelah `git add`, baru terlihat di `git diff --staged`. Ini alasan `git status` selalu dijalankan lebih dulu.

---

## 6. Commit yang baik

**Atomic commit** berarti satu commit berisi satu perubahan logis.

| Baik | Buruk |
|---|---|
| `Tambah fungsi bagi` | `update` |
| `Tolak pembagi nol di bagi` | `fix` |
| `Tambah test bagi` | `banyak perubahan` |
| `Rapikan README 1.8` | `final` |
| `Perbaiki typo di catatan 1.7` | `asdf` |

Aturan praktis:

- satu commit satu tujuan
- kode dan test untuk fitur yang sama boleh satu commit
- jangan campur refactor besar dengan fitur baru
- tulis pesan dalam bentuk perintah: `Tambah`, `Perbaiki`, `Rapikan`, `Hapus`
- jelaskan **apa** dan **kenapa**, bukan hanya "update"
- commit sebelum pindah tugas
- jangan commit `.env`, API key, password, atau file data besar

Contoh pesan yang lebih lengkap:

```
Tolak pembagi nol di fungsi bagi

Sebelumnya bagi(10, 0) melempar ZeroDivisionError mentah.
Sekarang fungsi melempar ValueError dengan pesan yang jelas,
dan test baru memeriksa perilaku itu.
```

Untuk pesan panjang, gunakan editor:

```bash
git commit
```

Untuk latihan, `git commit -m "..."` cukup.

Commit yang baik menjawab dua pertanyaan:

```
apa yang berubah?
kenapa perubahan itu perlu?
```

---

## 7. Melihat history

```bash
$ git log --oneline --graph --decorate
*   46c2f52 (HEAD -> main) Gabung fitur kali dan bagi
|\
| * 32b2bbb (fitur-bagi) Tambah fungsi bagi
* | 5a56a2d Tambah fungsi kali
|/
* b20dc43 Tambah fungsi kurang
* 9e7c840 Tambah fungsi tambah
```

| Bagian | Arti |
|---|---|
| `HEAD -> main` | commit yang sedang aktif di branch `main` |
| `fitur-bagi` | branch fitur |
| `*` | commit |
| garis graph | cabang dan merge |

Perintah lain:

```bash
git show HEAD
git show HEAD~1
git diff HEAD~1..HEAD
git log --oneline -- kalkulator.py
git log --oneline --graph --decorate --all
```

`HEAD~1` berarti satu commit sebelum HEAD. `--all` menampilkan semua branch, bukan hanya branch aktif.

Gunakan history untuk menjawab:

- perubahan ini masuk kapan?
- siapa yang mengubah baris ini?
- commit mana yang merusak perilaku?
- file ini terakhir diubah di commit mana?

---

## 8. Membatalkan perubahan

| Kebutuhan | Perintah | Catatan |
|---|---|---|
| Buang perubahan file yang belum di-commit | `git restore file.py` | perubahan hilang permanen |
| Keluarkan file dari staging | `git restore --staged file.py` | file tetap berubah di working directory |
| Perbaiki pesan commit terakhir | `git commit --amend` | hanya untuk commit lokal |
| Batalkan commit terakhir, perubahan tetap ada | `git reset --soft HEAD~1` | advanced, lokal saja |
| Simpan perubahan sementara | `git stash` | nanti |

Aturan penting:

- Jangan `git restore` kalau belum yakin. Perubahan yang belum di-commit bisa hilang.
- Jangan `--amend` atau `reset` pada commit yang sudah di-push dan dipakai orang lain.
- Kalau ragu, commit dulu di branch sementara. Commit lebih aman daripada kehilangan pekerjaan.
- `git restore` adalah perintah baru. Di Git lama, padanannya `git checkout -- file.py`.

`git restore --staged` hanya mengeluarkan file dari staging. Isi file tidak berubah.

```
sebelum:  modified + staged
sesudah:  modified, belum staged
```

---

## 9. Branch

**Branch** adalah pointer yang bisa bergerak ke commit. Branch memungkinkan kamu mencoba fitur tanpa mengubah `main`.

```
main:     A --- B --- C
                    \
fitur:               D --- E
```

Perintah:

```bash
git branch                  # lihat branch
git switch -c fitur-bagi    # buat dan pindah ke branch baru
git switch main             # pindah ke main
git merge fitur-bagi        # gabung fitur-bagi ke branch aktif
```

Contoh:

```bash
$ git branch
* fitur-bagi
  main

$ git switch main
Switched to branch 'main'

$ git merge fitur-bagi
```

`main` hanyalah nama branch, bukan hal yang ajaib. Banyak repo memakai `main`, sebagian masih memakai `master`.

### Fast-forward vs three-way merge

```
Fast-forward:
main: A --- B
             \
fitur:        C --- D
setelah merge:
main: A --- B --- C --- D
```

```
Three-way merge:
main:  A --- B --- E
             \
fitur:        C --- D
setelah merge:
main:  A --- B --- E --- M
             \         /
fitur:        C --- D
```

`M` adalah merge commit. Git membuatnya kalau kedua branch sama-sama punya commit baru.

| Jenis merge | Kapan terjadi | Hasil |
|---|---|---|
| Fast-forward | branch tujuan belum punya commit baru | pointer maju, tanpa merge commit |
| Three-way | kedua branch punya commit baru | merge commit |

Gunakan branch untuk:

- fitur baru
- percobaan yang mungkin dibuang
- perbaikan bug yang terpisah dari pekerjaan lain
- review sebelum masuk `main`

---

## 10. Conflict

Conflict terjadi kalau dua branch mengubah baris yang sama.

```bash
$ git merge fitur-bagi
Auto-merging kalkulator.py
CONFLICT (content): Merge conflict in kalkulator.py
Automatic merge failed; fix conflicts and then commit the result.
```

`git status` menunjukkan:

```bash
$ git status --short
UU kalkulator.py
```

Isi file:

```text
def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


<<<<<<< HEAD
def kali(a, b):
    return a * b
=======
def bagi(a, b):
    return a / b
>>>>>>> fitur-bagi
```

Arti penanda:

| Penanda | Arti |
|---|---|
| `<<<<<<< HEAD` | versi branch yang sedang aktif |
| `=======` | pemisah |
| `>>>>>>> fitur-bagi` | versi branch yang di-merge |

Cara menyelesaikan:

1. Edit file.
2. Pilih atau gabungkan kedua versi.
3. Hapus semua penanda `<<<<<<<`, `=======`, `>>>>>>>`.
4. `git add kalkulator.py`
5. `git commit`

Contoh hasil akhir:

```python
def kali(a, b):
    return a * b


def bagi(a, b):
    return a / b
```

```bash
$ git add kalkulator.py
$ git commit -m "Gabung fitur kali dan bagi"
```

Jangan menyelesaikan conflict dengan menghapus file begitu saja. Itu membuang perubahan orang lain dan perubahanmu sendiri.

Setelah conflict selesai:

```bash
git status
git log --oneline --graph --decorate
```

Pastikan tidak ada file `UU` yang tersisa dan history terlihat masuk akal.

Conflict bukan tanda kamu gagal. Conflict adalah hal normal saat dua perubahan menyentuh bagian yang sama.

---

## 11. Remote basics

Remote adalah salinan repo di server, misalnya GitHub.

```bash
git remote -v
git push
git pull
git fetch
```

| Perintah | Arti |
|---|---|
| `git remote -v` | lihat alamat remote |
| `git push` | kirim commit lokal ke remote |
| `git pull` | ambil perubahan remote lalu merge ke branch lokal |
| `git fetch` | ambil perubahan remote tanpa merge |
| `origin` | nama default remote |
| `origin/main` | branch `main` di remote |

Alur kerja:

```
git pull          -> ambil perubahan terbaru
kerjakan kode
git status
git diff
git add
git commit
git push          -> kirim ke remote
```

Push pertama kali biasanya butuh nama remote dan branch:

```bash
git push -u origin main
```

Setelah `-u`, cukup `git push` untuk branch itu.

`git pull` adalah gabungan `git fetch` dan `git merge`. Kalau remote berubah dan lokal juga berubah, `git pull` bisa menghasilkan merge atau conflict. Selesaikan seperti conflict biasa.

Kalau push ditolak:

```bash
$ git push
! [rejected]        main -> main (fetch first)
```

Jangan langsung force push. Jalankan:

```bash
git pull
```

Selesaikan conflict kalau ada, lalu push lagi.

Jangan `git push --force` ke branch bersama. Itu bisa menghapus commit orang lain.

---

## 12. `.gitignore`

`.gitignore` menentukan file yang tidak boleh masuk Git.

Contoh isi repo ini:

```
# build artifacts (bisa dibuat ulang, jangan di-commit)
greet
*.o
*.obj
*.exe
a.out

# Python
__pycache__/
*.py[cod]
*.egg-info/
.venv/
venv/
.env

# editor / OS
.vscode/
.idea/
.DS_Store
```

| File | Kenapa diabaikan |
|---|---|
| `__pycache__/` | dibuat ulang otomatis |
| `*.pyc` | bytecode, bukan source |
| `.venv/` | environment lokal |
| `.env` | bisa berisi secret |
| data besar | tidak cocok untuk Git |

Cek:

```bash
git status --ignored
```

Kalau file sudah terlanjur di-track, menambah ke `.gitignore` tidak cukup. Keluarkan dari index:

```bash
git rm --cached file.py
```

File tetap ada di disk, tapi tidak lagi di-track.

Kalau secret sudah terlanjur di-commit, menghapus file di commit baru tidak cukup. Anggap secret itu bocor, lalu rotasi key. Membersihkan history adalah topik lanjutan dan tidak dibahas di sini.

`.gitignore` hanya memengaruhi file yang belum di-track. File yang sudah masuk repository tetap dilacak sampai dikeluarkan dari index.

---

## 13. Jebakan umum

| Jebakan | Gejala | Perbaikan |
|---|---|---|
| `git add .` tanpa melihat diff | file yang tidak diinginkan ikut commit | `git status`, `git diff`, pilih file |
| Commit terlalu besar | sulit review dan revert | pecah per perubahan logis |
| Pesan `update` atau `fix` | history tidak informatif | sebut apa yang berubah |
| Commit secret | API key bocor | hapus, rotasi key, tambah `.gitignore` |
| Commit `__pycache__` | repo kotor | `.gitignore`, `git rm --cached` |
| Force push branch bersama | commit orang lain hilang | hindari, komunikasikan dulu |
| Amend commit yang sudah di-push | history orang lain rusak | hanya untuk commit lokal |
| Tidak pull sebelum push | push ditolak | `git pull`, selesaikan conflict |
| Panik saat conflict | file dihapus | edit, pilih versi, `git add`, `git commit` |
| Commit saat detached HEAD | commit tidak di branch | `git switch -c nama-branch` |
| Git dipakai sebagai backup saja | commit berantakan | commit atomik dan bermakna |

### Detached HEAD

**Detached HEAD** berarti HEAD menunjuk langsung ke commit, bukan ke branch.

```
HEAD -> commit lama
main -> commit terbaru
```

Kalau kamu membuat commit di keadaan ini, commit itu tidak terikat ke branch. Buat branch baru sebelum commit:

```bash
git switch -c percobaan
```

## 14. Ringkasan

| Kebutuhan | Perintah | Catatan |
|---|---|---|
| Lihat posisi perubahan | `git status` | untracked, modified, staged |
| Lihat detail belum staged | `git diff` | perubahan di working directory |
| Lihat detail staged | `git diff --staged` | yang akan masuk commit |
| Pilih perubahan | `git add <file>` | pindah ke staging area |
| Simpan snapshot | `git commit -m "..."` | satu perubahan logis per commit |
| Buang edit belum di-commit | `git restore <file>` | perubahan hilang permanen |
| Keluarkan dari staging | `git restore --staged <file>` | file tetap berubah di working directory |
| Perbaiki pesan commit terakhir | `git commit --amend` | hanya untuk commit lokal |
| Batalkan commit terakhir | `git reset --soft HEAD~1` | advanced, lokal saja |
| Simpan sementara | `git stash` | ambil lagi nanti |
| Buat dan pindah branch | `git switch -c nama` | branch baru dari commit aktif |
| Pindah branch | `git switch nama` | pastikan working directory bersih |
| Lihat branch | `git branch` | tanda `*` menandakan branch aktif |
| Gabung branch | `git merge nama` | fast-forward atau three-way |
| Lihat history | `git log --oneline --graph` | tambah `--decorate` untuk nama branch |
| Abaikan file | `.gitignore` | venv, cache, artefak build |
| Kirim ke remote | `git push` | jangan force push di branch bersama |

Glossary singkat:

| Istilah | Arti |
|---|---|
| **Working directory** | File yang sedang kamu edit di disk |
| **Staging area** | Daftar perubahan yang dipilih untuk commit berikutnya |
| **Commit** | Snapshot perubahan dengan pesan dan identitas penulis |
| **HEAD** | Penunjuk ke commit yang sedang aktif |
| **Branch** | Pointer yang bisa bergerak ke commit |
| **Fast-forward** | Merge yang hanya memajukan pointer, tanpa merge commit |
| **Three-way merge** | Merge yang membuat merge commit karena kedua branch punya commit baru |
| **Conflict** | Dua sisi mengubah bagian yang sama sehingga Git tidak bisa memilih otomatis |
| **Atomic commit** | Satu commit berisi satu perubahan logis |

Tiga area: working directory -> staging area -> repository. `git add` memilih, `git commit` menyimpan.

---

---

## 15. Latihan (opsional)

**Wajib:** praktikkan alur harian di repo scratch, bukan di repo utama.

**Command yang dipakai:**

- `git init`
- `git status`, `git status --short`
- `git diff`, `git diff --staged`
- `git add`
- `git commit -m`
- `git log --oneline`, `git log --oneline --graph --decorate`
- `git show`
- `git restore`, `git restore --staged`
- `git branch`, `git switch`, `git switch -c`
- `git merge`
- `git remote -v`, `git push`, `git pull`
- `git rm --cached`

Semua sudah dijelaskan di atas.

**Opsional, tanpa deadline:**

1. Buat repo scratch. Buat dua file. Stage satu file, commit, lalu cek `git status`.
2. Ubah satu file. Jalankan `git diff`, lalu `git add`, lalu `git diff --staged`.
3. Buat tiga commit kecil dengan pesan yang jelas.
4. Buat branch `fitur-bagi`, tambah function, commit, lalu merge ke `main`.
5. Buat conflict dengan mengubah baris yang sama di dua branch. Selesaikan sampai `git status` bersih.
6. Jalankan `git log --oneline --graph --decorate` dan jelaskan setiap penanda.
7. Stage satu file, lalu `git restore --staged`. Pastikan perubahannya masih ada.
8. Ubah file, lalu `git restore`. Pastikan perubahannya hilang.
9. Tambah `__pycache__/` ke `.gitignore`, lalu cek `git status --ignored`.
10. Push satu branch ke remote, lalu `git pull` di branch lain.
11. Tulis satu commit message dengan subject dan body.
12. Cari satu commit lama dengan `git show` dan jelaskan isinya.

Tidak perlu dikumpulkan.

---

## 16. Checklist

- [ ] Bisa menjelaskan working directory, staging area, dan repository.
- [ ] Bisa membaca `git status` dan `git diff`.
- [ ] Bisa memilih file yang masuk commit.
- [ ] Bisa menulis commit message yang jelas.
- [ ] Bisa membaca `git log --oneline --graph`.
- [ ] Bisa membuat branch dan merge.
- [ ] Bisa menyelesaikan conflict.
- [ ] Bisa membatalkan perubahan yang belum di-commit.
- [ ] Bisa menjelaskan kenapa force push berbahaya.
- [ ] Bisa menjelaskan beda Git workflow dan CI/CD.
- [ ] Bisa menjelaskan fungsi `.gitignore`.
- [ ] Bisa menjelaskan apa itu detached HEAD.

---

## 17. Referensi resmi

- Git documentation: <https://git-scm.com/doc>
- Pro Git book: <https://git-scm.com/book/en/v2>
- GitHub Docs: <https://docs.github.com/>
- `git help <command>`, misalnya `git help status`

---

Topik berikutnya: **[1.10 Command line & environment](../1.10-command-line/README.md)**.

---

**Navigasi:** [<< Previous: 1.8 Testing](../1.8-testing/README.md) | [Daftar isi](../../README.md) | [Next: 1.10 Command line & environment >>](../1.10-command-line/README.md)
