class Tim:
    def __init__(self, anggota):
        self.anggota = anggota

    def __len__(self):
        return len(self.anggota)

    def __getitem__(self, index):
        return self.anggota[index]


t = Tim(["Berd", "Sari"])
print(len(t))    # 2
print(t[0])      # Berd
print(t[-1])     # Sari
