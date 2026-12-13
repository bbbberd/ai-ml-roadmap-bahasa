class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self, batas=60):
        return "Lulus" if self.nilai >= batas else "Tidak lulus"

    def __str__(self):
        return f"Siswa({self.nama}: {self.nilai})"

s1 = Siswa("Berd", 80)
s2 = Siswa("Budi", 55)

print(s1.status(), "|", s2.status())
print(s1, "|", s2)
