class SaldoTidakCukup(ValueError):
    pass

class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def tambah(self, jumlah):
        self.saldo += jumlah

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            raise SaldoTidakCukup(f"Kurang {jumlah - self.saldo}")
        self.saldo -= jumlah

d = Dompet(100)
d.tambah(50)
try:
    d.tarik(200)
except SaldoTidakCukup as e:
    print("Gagal:", e)
