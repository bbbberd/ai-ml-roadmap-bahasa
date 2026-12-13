def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        raise ValueError("Pembagi tidak boleh nol")
    return a / b

def rata_rata(numbers):
    if not numbers:
        raise ValueError("List angka tidak boleh kosong")
    return sum(numbers) / len(numbers)
