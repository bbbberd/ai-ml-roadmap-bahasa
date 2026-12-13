class Kelas:
    siswa = []

    def tambah(self, nama):
        self.siswa.append(nama)

a = Kelas()
b = Kelas()
a.tambah("Berd")
print(b.siswa)
