# Bocor (semua instance berbagi 1 list yang sama)
class GrupBocor:
    anggota = []

a, b = GrupBocor(), GrupBocor()
a.anggota.append("Berd")
print("Bocor:", b.anggota)  # ['Berd'] -> ikut berubah!

# Aman (setiap instance membuat list baru di __init__)
class GrupAman:
    def __init__(self):
        self.anggota = []

x, y = GrupAman(), GrupAman()
x.anggota.append("Berd")
print("Aman :", y.anggota)  # [] -> tetap kosong
