class Mobil:
    roda = 4  # Class attribute (tersimpan di Mobil.__dict__)
    def __init__(self, warna):
        self.warna = warna  # Instance attribute (tersimpan di m.__dict__)

m = Mobil("Merah")
print("Instance dict:", m.__dict__)        # {'warna': 'Merah'}
print("Class dict   :", "roda" in Mobil.__dict__)  # True

