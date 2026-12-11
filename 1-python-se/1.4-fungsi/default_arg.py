# 1. VERSI BOCOR (Mutable Default Argument)
def tambah_siswa_bocor(nama, daftar=[]):
    daftar.append(nama)
    return daftar, id(daftar)


hasil_1, id_1 = tambah_siswa_bocor("Berd")
hasil_2, id_2 = tambah_siswa_bocor("Sari")

print("=== Versi Bocor ===")
print(f"Panggilan 1: {hasil_1} | id: {id_1}")
print(f"Panggilan 2: {hasil_2} | id: {id_2}")  # 'Berd' ikut terbawa!

# Bukti bahwa kedua pemanggilan memakai objek list yang persis sama di memori
assert id_1 == id_2
assert hasil_2 == ["Berd", "Sari"]


# 2. VERSI PERBAIKAN (Menggunakan Sentinel None)
def tambah_siswa_aman(nama, daftar=None):
    if daftar is None:
        daftar = []
    daftar.append(nama)
    return daftar, id(daftar)


aman_1, id_aman_1 = tambah_siswa_aman("Berd")
aman_2, id_aman_2 = tambah_siswa_aman("Sari")

print("\n=== Versi Aman ===")
print(f"Panggilan 1: {aman_1} | id: {id_aman_1}")
print(f"Panggilan 2: {aman_2} | id: {id_aman_2}")  # Bersih, hanya ['Sari']

# Bukti bahwa setiap pemanggilan membuat objek list baru di alamat memori berbeda
assert id_aman_1 != id_aman_2
assert aman_2 == ["Sari"]
