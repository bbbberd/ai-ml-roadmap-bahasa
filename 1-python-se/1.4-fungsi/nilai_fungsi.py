BATAS_LULUS_DEFAULT = 60


def hitung_status(nilai, batas=BATAS_LULUS_DEFAULT):
    """Mengembalikan 'belum dinilai', 'lulus', atau 'tidak lulus' berdasarkan batas."""
    if nilai is None:
        return "belum dinilai"
    if nilai >= batas:
        return "lulus"
    return "tidak lulus"


def cari_gagal_pertama(siswa, batas=BATAS_LULUS_DEFAULT):
    """Mengembalikan nama siswa pertama yang berstatus 'tidak lulus', atau None jika tidak ada yang gagal (termasuk bila data kosong atau semua belum dinilai)."""
    for nama, nilai in siswa:
        if hitung_status(nilai, batas) == "tidak lulus":
            return nama
    return None


def ada_yang_dinilai(siswa):
    """Mengembalikan True jika minimal ada satu siswa dengan nilai bukan None."""
    return any(nilai is not None for _, nilai in siswa)


def ringkas(siswa, batas=BATAS_LULUS_DEFAULT):
    """Mengembalikan satu kalimat ringkasan akhir status kelulusan seluruh siswa."""
    if not siswa:
        return "Tidak ada data."
    if not ada_yang_dinilai(siswa):
        return "Belum ada siswa yang dinilai."

    gagal_pertama = cari_gagal_pertama(siswa, batas)
    if gagal_pertama is not None:
        return f"Siswa pertama yang tidak lulus: {gagal_pertama}"

    return "Semuanya lulus."

kasus_uji = [
    ("Data asli (batas default 60)", [
        ("Berd", 80),
        ("Sari", 95),
        ("Tono", None),
        ("Ayu", 0),
        ("Budi", 55),
    ]),
    ("Data asli (batas 85 — uji konsistensi batas)", [
        ("Berd", 80),
        ("Sari", 95),
        ("Tono", None),
        ("Ayu", 0),
        ("Budi", 55),
    ]),
    ("List kosong", []),
    ("Satu siswa saja (lulus)", [("Dina", 75)]),
    ("Semua lulus", [("Berd", 80), ("Sari", 95), ("Andi", 60)]),
    ("Semua None", [("Tono", None), ("Rina", None)]),
]

for nomor_kasus, (nama_kasus, data_siswa) in enumerate(kasus_uji, start=1):
    # Menentukan batas khusus untuk membuktikan konsistensi antara detail & ringkasan
    batas_uji = 85 if "batas 85" in nama_kasus else BATAS_LULUS_DEFAULT

    print(f"=== Kasus {nomor_kasus}: {nama_kasus} ===")
    if not data_siswa:
        print("(Kosong)")
    else:
        for nomor, (nama, nilai) in enumerate(data_siswa, start=1):
            status = hitung_status(nilai, batas_uji)
            print(f"{nomor}. {nama}: {status}")

    print(f"Ringkasan: {ringkas(data_siswa, batas_uji)}\n")
