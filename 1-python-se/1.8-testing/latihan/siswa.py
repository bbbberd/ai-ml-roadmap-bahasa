class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self, batas=60):
        return "Lulus" if self.nilai >= batas else "Tidak Lulus"

class Tim:
    def __init__(self, anggota):
        self.anggota = list(anggota)

    def __len__(self):
        return len(self.anggota)

    def __getitem__(self, index):
        return self.anggota[index]
