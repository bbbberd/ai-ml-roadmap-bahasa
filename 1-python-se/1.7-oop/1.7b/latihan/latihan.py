# 1. Inheritance & Polymorphism
class Hewan:
    def suara(self):
        return "..."

class Anjing(Hewan):
    def suara(self):
        return "Guk!"

class Kucing(Hewan):
    def suara(self):
        return "Meong!"

# 2 & 5. Siswa (dengan __eq__ dan __hash__) & SiswaBerprestasi
class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def status(self, batas=60):
        return "Lulus" if self.nilai >= batas else "Tidak Lulus"

    def __eq__(self, other):
        return isinstance(other, Siswa) and (self.nama, self.nilai) == (other.nama, other.nilai)

    def __hash__(self):
        return hash((self.nama, self.nilai))

class SiswaBerprestasi(Siswa):
    def __init__(self, nama, nilai, prestasi):
        super().__init__(nama, nilai)
        self.prestasi = prestasi

    def status(self, batas=60):
        return f"{super().status(batas)} (Prestasi: {self.prestasi})"

# 3. Composition (Mobil & Mesin)
class Mesin:
    def __init__(self, tipe):
        self.tipe = tipe

class Mobil:
    def __init__(self, mesin):
        self.mesin = mesin

    def info(self):
        return f"Mobil bermesin {self.mesin.tipe}"

# 4. Duck Typing
class Server:
    def status(self):
        return "Online"

def cetak_status(obj):
    print("Status:", obj.status())

# 6. __len__ dan __getitem__ pada Tim
class Tim:
    def __init__(self, anggota):
        self.anggota = list(anggota)

    def __len__(self):
        return len(self.anggota)

    def __getitem__(self, index):
        return self.anggota[index]

# 7. __add__ pada Vektor
class Vektor:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vektor(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Vektor({self.x}, {self.y})"

# 8. Custom Exception & Dompet
class SaldoTidakCukup(ValueError):
    pass

class Dompet:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def tarik(self, jumlah):
        if jumlah > self.saldo:
            raise SaldoTidakCukup(f"Saldo {self.saldo} kurang untuk tarik {jumlah}")
        self.saldo -= jumlah


# === EKSEKUSI PROGRAM ===
if __name__ == "__main__":
    print("--- 1. Polymorphism ---")
    for h in [Anjing(), Kucing()]:
        print(h.suara())

    print("\n--- 2. Inheritance & Override ---")
    sb = SiswaBerprestasi("Sari", 95, "Olimpiade")
    print(sb.status())

    print("\n--- 3. Composition ---")
    m = Mobil(Mesin("Bensin"))
    print(m.info())
    m.mesin = Mesin("Listrik")
    print(m.info())

    print("\n--- 4. Duck Typing ---")
    cetak_status(sb)
    cetak_status(Server())

    print("\n--- 5. Set & Hash ---")
    kumpulan = {Siswa("Berd", 80), Siswa("Berd", 80)}
    print("Jumlah di set:", len(kumpulan))

    print("\n--- 6. Len & Getitem ---")
    tim = Tim(["Berd", "Sari", "Ayu"])
    print(len(tim), "|", tim[1])

    print("\n--- 7. Operator Overloading (+) ---")
    print(Vektor(2, 3) + Vektor(4, 1))

    print("\n--- 8. Custom Exception ---")
    d = Dompet(50)
    try:
        d.tarik(100)
    except SaldoTidakCukup as e:
        print("Error:", e)
