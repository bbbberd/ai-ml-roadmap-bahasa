class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self):
        return "lulus" if self.nilai >= 60 else "tidak lulus"

class Robot:
    def status(self):
        return "aktif"


def cetak_status(obj):
    print(obj.status())


cetak_status(Siswa("Berd", 90))   # lulus
cetak_status(Robot())             # aktif
