siswa = [
    ("Berd", 80),
    ("Sari", 95),
    ("Tono", None),
    ("Ayu", 0),
    ("Budi", 55),
]

# --- Bagian A ---
print("\n=== Bagian A ===")
if not siswa:
    print("Tidak ada data")
else:
    for nomor, (nama, nilai) in enumerate(siswa, start=1):
        if nilai is None:
            status = "belum dinilai"
        elif nilai >= 60:
            status = "lulus"
        else:
            status = "tidak lulus"

        print(f"{nomor}. {nama}: {status}")

# --- Bagian B ---
print("\n=== Bagian B ===")
if not siswa:
    print("Tidak ada data")
else:
    i = 0
    tidak_lulus = False
    ada_nilai = False

    while i < len(siswa):
        nama, nilai = siswa[i]

        # Memastikan nilai bukan None
        if nilai is not None:
            ada_nilai = True
            if nilai < 60:
                print(f"Siswa pertama yang tidak lulus: {nama}")
                tidak_lulus = True
                break

        # Menaikan indeks agar tidak infinite loop
        i += 1

    if not tidak_lulus:
        if ada_nilai:
            print("Semuanya lulus.")
        else:
            print("Belum ada siswa yang dinilai.")
