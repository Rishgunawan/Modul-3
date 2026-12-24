# FatigueGuard — Sistem Penilaian Risiko Kelelahan Pengemudi (Fuzzy Mamdani)

Asesmen Modul 3 Logika Fuzzy — Lalu Muh Harista Gunawan (NIM 240306053), S1 Teknologi Informasi, UIN Mataram.

Aplikasi web Streamlit yang menilai risiko kelelahan pengemudi dari **jam kerja**, **waktu istirahat**, dan **jarak tempuh** memakai Fuzzy Inference System **Mamdani** (27 aturan, AND/implikasi = MIN, agregasi = MAX, defuzzifikasi = Centroid). Model dilanjutkan dari Asesmen Modul 2 tanpa mengubah parameter.

## Instalasi & Menjalankan
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (PowerShell/CMD)
pip install -r requirements.txt
streamlit run src/app.py
```
Aplikasi terbuka di `http://localhost:8501`.

## Struktur
```text
Modul-3/Asesmen3_<NIM>_<Nama>/
├── README.md                      # Dokumentasi teknis & panduan instalasi
├── requirements.txt               # Daftar dependensi pustaka Python
├── data/
│   └── test_cases.csv             # Dataset pengujian minimal 10 kasus
├── src/
│   ├── __init__.py
│   ├── fuzzy_engine.py            # Logika murni inferensi fuzzy
│   └── app.py                     # Antarmuka web interaktif Streamlit
├── assets/
│   └── screenshot_aplikasi.png    # Gambar tangkapan layar antarmuka
└── demo/
    └── link_video_demo.txt        # Tautan video rekaman demo (YouTube / Google Drive)
```

## Pengujian
```bash
python evaluasi.py       # MAE, RMSE, kesesuaian kategori, waktu komputasi, grafik
python uji_blackbox.py   # 13 kasus uji black-box
```
Hasil ringkas: N = 20, MAE = 7,66, RMSE = 9,70, kesesuaian kategori 85%, rata-rata 0,16 ms/kasus; black-box 13/13 PASS.
Verifikasi: kelima skenario Modul 2 menghasilkan skor yang sama persis (20,46; 50,00; 50,00; 80,48; 82,97).

> **Catatan:** kolom `target_pakar` pada `data/test_cases.csv` adalah penilaian pembanding yang disusun penulis, bukan data lapangan. Lihat `laporan_akhir.md` bagian Keterbatasan.
