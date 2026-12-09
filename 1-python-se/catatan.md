# Catatan

## Kemungkinan error yang kamu dapat dari praktik Tugas 1

### Runtime Error (`NameError`)
```bash
berd@Berd:~/ai-ml-project/phase-1$ python3 profil.py 
Traceback (most recent call last):
  File "/home/berd/ai-ml-project/phase-1/profil.py", line 5, in <module>
    prnt("Halo python pertama, nama " + nama + " tinggal di " + kota + " b
erumur " + str(umur))
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

### Syntax Error
```bash
berd@Berd:~/ai-ml-project/phase-1$ python3 profil.py 
  File "/home/berd/ai-ml-project/phase-1/profil.py", line 5
    print(Halo python pertama, nama " + nama + " tinggal di " + kota + " b
erumur " + str(umur))
                                                                          
       ^
SyntaxError: unterminated string literal (detected at line 5)
```

### Runtime Error (`TypeError`)
```bash
berd@Berd:~/ai-ml-project/phase-1$ python3 profil.py  
Traceback (most recent call last):
  File "/home/berd/ai-ml-project/phase-1/profil.py", line 5, in <module>
    print("Halo python pertama, nama " + nama + " tinggal di " + kota + " 
berumur " + umur)
          ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~^~~~~~
TypeError: can only concatenate str (not "int") to str
```

## Cara membaca traceback diatas, baris per baris:

| Bagian | Artinya |
| --- | --- |
| `Traceback (most recent call last):` | "berikut jejak pemanggilan, dari yang terlama ke terbaru" |
| `File ".../profil.py", line 5` | error terjadi di file itu, baris 5 |
| potongan kode + `~~~~^~~~~` | kode di sekitar error; ^ menunjuk posisi yang gagal |
| `TypeError: can only concatenate str (not "int") to str` | inilah pesannya |

- **SyntaxError** = ada pelanggaran aturan penulisan bahasa. Program belum dijalankan sama sekali. Baris terakhirnya literally `SyntaxError: ....`
- **TypeError** = penulisan sudah valid, program sudah berjalan sampai baris 5, lalu operasi di baris itu tidak masuk akal untuk tipe datanya.

**Baca baris terakhir dulu** (itu jenis errornya), lalu nomor barisnya, lalu baru kodenya. Itu urutan yang benar. Perhatikan juga: karena ini TypeError, artinya **baris 1–4 sudah jalan normal**. Itu bukti file-mu valid secara penulisan.

## Apa yang sebenarnya salah

Pesan `can only concatenate str (not "int") to str` artinya: operator + untuk teks hanya mau menempelkan **teks dengan teks**. Kamu menempelkan teks dengan sebuah **int** (integer = bilangan bulat).

Kenapa Python menolak? Karena `+` punya arti berbeda tergantung tipe:
- `str + str` → menggabungkan teks
- `int + int` → penjumlahan angka

Kalau dicampur, Python **menolak menebak**. Ini keputusan desain yang bagus: lebih baik error jelas daripada diam-diam menghasilkan sesuatu yang kacau. (Contoh bahasa yang suka menebak: JavaScript, itu sumber bug legendaris, nanti kita bahas.)

Jadi masalahnya ada di variabel yang berisi **angka**, yang kamu perlakukan sebagai teks. Tebak sendiri: di antara ketiga variabelmu, mana yang int?

## Satu cek cepat

Perhatikan potongannya terlihat terlipat jadi dua baris di terminal. Pastikan itu **hanya wrapping tampilan**, bukan kamu menekan Enter di tengah string. Kalau kamu benar-benar memecah string ke baris baru tanpa penutup kutip, errornya akan `SyntaxError`, bukan `TypeError`. Karena ini `TypeError`, kemungkinan besar cuma wrap, tapi pastikan.

## Hint (level 1 — area saja)
Ada **function bawaan Python** untuk mengubah sebuah nilai menjadi teks. Namanya ada di dokumentasi resmi, di bagian Built-in Functions. Cari di sana, ini juga latihan English-mu.
