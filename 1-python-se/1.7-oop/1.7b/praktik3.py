class Mesin:
    def __init__(self, tenaga):
        self.tenaga = tenaga

    def nyala(self):
        return f"mesin {self.tenaga} hp menyala"

class Mobil:
    def __init__(self, nama, mesin):
        self.nama = nama
        self.mesin = mesin

    def nyalakan(self):
        return f"{self.nama}: {self.mesin.nyala()}"

m = Mobil("Avanza", Mesin(100))
print(m.nyalakan())
