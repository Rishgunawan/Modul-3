"""
evaluasi.py - Evaluasi batch sistem fuzzy pada data/test_cases.csv
Menghasilkan: MAE, RMSE, waktu komputasi, grafik aktual vs prediksi,
dan file data/test_cases.csv.

Jalankan dari folder proyek:  python Praktikum12_240306053.py
"""
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.fuzzy_engine import infer, risk_category

BASE = Path(__file__).parent
df = pd.read_csv(BASE / "data" / "test_cases.csv")

# --- preprocessing: cek nilai hilang & rentang semesta ---
kolom = ["jam_kerja", "waktu_istirahat", "jarak_tempuh", "target_pakar"]
assert not df[kolom].isna().any().any(), "Dataset memiliki nilai hilang."

# --- batch testing + waktu komputasi ---
prediksi, waktu_ms = [], []
for _, r in df.iterrows():
    t0 = time.perf_counter()
    skor = infer(r.jam_kerja, r.waktu_istirahat, r.jarak_tempuh)[0]
    waktu_ms.append((time.perf_counter() - t0) * 1000)
    prediksi.append(round(skor, 2))

df["prediksi_fuzzy"] = prediksi
df["kategori_fuzzy"] = [risk_category(p) for p in prediksi]
df["kategori_pakar"] = [risk_category(t) for t in df.target_pakar]
df["error_absolut"] = (df.target_pakar - df.prediksi_fuzzy).abs().round(2)
df["error_kuadrat"] = ((df.target_pakar - df.prediksi_fuzzy) ** 2).round(2)
df["waktu_ms"] = np.round(waktu_ms, 3)

mae = df.error_absolut.mean()
rmse = np.sqrt(df.error_kuadrat.mean())
akurasi_kat = (df.kategori_fuzzy == df.kategori_pakar).mean() * 100

print("=" * 60)
print(f"Jumlah kasus uji (N)        : {len(df)}")
print(f"MAE                         : {mae:.3f} poin")
print(f"RMSE                        : {rmse:.3f} poin")
print(f"Kesesuaian kategori         : {akurasi_kat:.1f}%")
print(f"Waktu komputasi rata-rata   : {df.waktu_ms.mean():.2f} ms/kasus")
print(f"Waktu komputasi maksimum    : {df.waktu_ms.max():.2f} ms")
print("=" * 60)
print("\n2 kasus dengan error terbesar:")
print(df.nlargest(2, "error_absolut")[
    ["id", "skenario", "target_pakar", "prediksi_fuzzy", "error_absolut"]
].to_string(index=False))

df.to_csv(BASE / "data" / "hasil_evaluasi.csv", index=False)

# --- grafik aktual vs prediksi ---
x = np.arange(1, len(df) + 1)
plt.figure(figsize=(10, 5.5))
plt.plot(x, df.target_pakar, "ro-", label="Target Pakar", linewidth=2)
plt.plot(x, df.prediksi_fuzzy, "bs--", label="Output Fuzzy Mamdani", linewidth=2)
plt.title(f"Target Pakar vs Prediksi Fuzzy (MAE={mae:.2f}, RMSE={rmse:.2f})",
          fontweight="bold")
plt.xlabel("Nomor Kasus Uji")
plt.ylabel("Skor Risiko Kelelahan")
plt.xticks(x)
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend()
plt.tight_layout()
(BASE / "assets").mkdir(exist_ok=True)
plt.savefig(BASE / "assets" / "evaluasi_prediksi_vs_aktual.png", dpi=200)
print("\nGrafik disimpan: assets/evaluasi_prediksi_vs_aktual.png")
