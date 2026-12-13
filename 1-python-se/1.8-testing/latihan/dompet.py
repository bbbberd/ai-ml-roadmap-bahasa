class SaldoTidakCukup(ValueError):
    pass

class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def tambah(self, jumlah):
        self.saldo += jumlah

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            raise SaldoTidakCukup("Saldo tidak mencukupi")
        self.saldo -= jumlah
