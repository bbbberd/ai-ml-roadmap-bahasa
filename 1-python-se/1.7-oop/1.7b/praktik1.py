class Hewan:
    def __init__(self, nama):
        self.nama = nama

    def bersuara(self):
        return "..."

    def __str__(self):
        return f"{self.nama}: {self.bersuara()}"

class Anjing(Hewan):
    def bersuara(self):
        return "guk"

class Kucing(Hewan):
    def bersuara(self):
        return "meong"

hewan = [Anjing("Bobi"), Kucing("Mimi")]
for h in hewan:
    print(h)
