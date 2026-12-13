class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __eq__(self, other):
        if not isinstance(other, Siswa):
            return False
        return self.nama == other.nama and self.nilai == other.nilai

    def __hash__(self):
        return hash((self.nama, self.nilai))


a = Siswa("Berd", 90)
b = Siswa("Berd", 90)

print(a == b)          # True
print(a is b)          # False
print(len({a, b}))     # 1, karena eq dan hash sama
