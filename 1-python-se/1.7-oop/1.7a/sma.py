class Siswa:
    sekolah = "SMA 1"

    def __init__(self, nama):
        self.nama = nama

a = Siswa("Berd")
b = Siswa("Sari")

print(a.sekolah)
print(b.sekolah)

a.sekolah = "SMA 2"
print(a.sekolah)
print(b.sekolah)
print(Siswa.sekolah)
