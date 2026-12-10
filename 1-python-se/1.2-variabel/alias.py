keranjang = ["satu", "dua"]
kedua = keranjang
kedua.append("tiga")

print("ID keranjang:", id(keranjang))
print("ID kedua:", id(kedua))
print("Isi keranjang:", keranjang)
print("Isi kedua:", kedua)

kedua = keranjang.copy()
kedua.append("empat")
print("Isi keranjang(copy):", keranjang)
print("Isi kedua(copy):", kedua)

bersarang = [["satu"], ["dua"]]
salinan_dangkal = bersarang.copy()
salinan_dangkal[0].append("satu_baru")

print("Isi bersarang:", bersarang)
print("Isi salinan_dangkal(copy):", salinan_dangkal)

keranjang_baru = ["satu", "dua"]
kedua_baru = keranjang_baru
kedua_baru += ["lima"]
print("Isi keranjang_baru setelah (+=):", keranjang_baru)
print("Isi kedua_baru setelah (+=):", kedua_baru)

keranjang_barulagi = ["satu", "dua"]
kedua_barulagi = keranjang_barulagi
kedua_barulagi = kedua_barulagi + ["enam"]
print("Isi keranjang_barulagi setelah (+):", keranjang_barulagi)
print("Isi kedua_barulagi setelah (+):", kedua_barulagi)

dicts = {1:"Berd", 2:"Jogja"}
dict_baru = dicts
dict_baru.update({3:"Kuliah"})
print("ID dict:", id(dicts))
print("ID dict_baru:", id(dict_baru))
print("Isi dict:", dicts)
print("Isi dict_baru:", dict_baru)

dict_kedua = dicts
dict_kedua |= {4:"belum kawin"}

print("Isi dict:", dicts)
print("Isi dict_kedua:", dict_kedua)
print("ID dict:", id(dicts))
print("ID dict_kedua:", id(dict_kedua))

dict_ketiga = dicts
dict_ketiga = dict_ketiga | {5:"belum kerja"}

print("Isi dict:", dicts)
print("Isi dict_ketiga:", dict_ketiga)
print("ID dict:", id(dicts))
print("ID dict_ketiga:", id(dict_ketiga))
