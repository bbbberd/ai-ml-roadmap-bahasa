class Hewan: pass
class Kucing(Hewan): pass

k = Kucing()

# isinstance() mendukung pewarisan (inheritance)
print(isinstance(k, Kucing))  # True
print(isinstance(k, Hewan))   # True

# type() is Class mengecek tipe persis (mengabaikan parent class)
print(type(k) is Kucing)      # True
print(type(k) is Hewan)       # False
