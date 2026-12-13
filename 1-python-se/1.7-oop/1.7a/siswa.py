class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self, batas=60):
        if self.nilai is None:
            return "belum dinilai"
        if self.nilai >= batas:
            return "lulus"
        return "tidak lulus"

    def __str__(self):
        return f"{self.nama}: {self.status()}"

a = Siswa("Berd", 90)
b = Siswa("Sari", 55)
print(a)
print(b)
