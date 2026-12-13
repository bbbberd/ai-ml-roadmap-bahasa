class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self):
        return "lulus" if self.nilai >= 60 else "tidak lulus"

class SiswaBerprestasi(Siswa):
    def __init__(self, nama, nilai, beasiswa):
        super().__init__(nama, nilai)
        self.beasiswa = beasiswa

    def status(self):
        dasar = super().status()
        if self.beasiswa:
            return dasar + " (beasiswa)"
        return dasar

s = SiswaBerprestasi("Berd", 90, True)
print(s.nama, s.nilai, s.beasiswa)
print(s.status())
