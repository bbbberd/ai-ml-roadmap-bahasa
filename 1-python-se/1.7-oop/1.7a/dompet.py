class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def tambah(self, jumlah):
        self.saldo += jumlah

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            raise ValueError(f"saldo tidak cukup: {self.saldo} < {jumlah}")
        self.saldo -= jumlah

d = Dompet(10000)
d.tambah(5000)
print(d.saldo)
d.tarik(7000)
print(d.saldo)
