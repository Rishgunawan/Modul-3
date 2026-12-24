"""
uji_blackbox.py - Pengujian Black-Box (Equivalence Partitioning + Boundary Value Analysis)
Output yang diharapkan ditetapkan dari logika basis aturan SEBELUM sistem dijalankan.
Jalankan: python uji_blackbox.py
"""
from pathlib import Path

import pandas as pd

from src.fuzzy_engine import hitung_risiko

# (id, skenario, jam, istirahat, jarak, ekspektasi)  ekspektasi: kategori atau "DITOLAK"
KASUS = [
    ("TC-01", "Batas bawah semesta (R01)",          0,    0,    0,      "Sedang"),
    ("TC-02", "Batas atas semesta (R27)",           24,   12,   1000,   "Tinggi"),
    ("TC-03", "Nilai tengah semua variabel",        8,    5,    500,    "Sedang"),
    ("TC-04", "Ringan: singkat, istirahat lama",    3,    8,    100,    "Rendah"),
    ("TC-05", "Berat: lama, istirahat kurang",      14,   1,    850,    "Tinggi"),
    ("TC-06", "Sangat ringan",                      0.5,  10,   20,     "Rendah"),
    ("TC-07", "Batas atas jam & istirahat, jarak 0",24,   12,   0,      "Sedang"),
    ("TC-08", "Transisi Singkat-Cukup-Dekat (R04)", 4,    3,    200,    "Rendah"),
    ("TC-09", "Jam negatif (di luar semesta)",      -2,   5,    500,    "DITOLAK"),
    ("TC-10", "Jam melebihi batas (28)",            28,   5,    500,    "DITOLAK"),
    ("TC-11", "Istirahat negatif",                  8,    -1,   500,    "DITOLAK"),
    ("TC-12", "Jarak tepat di atas batas (1000.1)", 8,    5,    1000.1, "DITOLAK"),
    ("TC-13", "Input bukan angka",                  "abc",5,    500,    "DITOLAK"),
]

baris, lulus = [], 0
for id_, ket, j, r, d, harap in KASUS:
    try:
        h = hitung_risiko(j, r, d)
        aktual = h["kategori"]
        detail = f"Skor {h['skor']:.2f} ({aktual})"
    except ValueError as e:
        aktual, detail = "DITOLAK", f"Pesan error: {e}"
    status = "PASS" if aktual == harap else "FAIL"
    lulus += status == "PASS"
    baris.append({"ID Uji": id_, "Skenario": ket, "Jam": j, "Istirahat": r,
                  "Jarak": d, "Diharapkan": harap, "Aktual": detail, "Status": status})

df = pd.DataFrame(baris)
print(df.to_string(index=False))
print(f"\nRingkasan: {lulus}/{len(df)} PASS")
df.to_csv(Path(__file__).parent / "data" / "hasil_blackbox.csv", index=False)
