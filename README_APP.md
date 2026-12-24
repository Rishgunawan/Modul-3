# Panduan Pengguna — FatigueGuard

## 1. Deskripsi Singkat
Aplikasi untuk memperkirakan **risiko kelelahan pengemudi** (Rendah / Sedang / Tinggi) berdasarkan jam kerja, waktu istirahat, dan jarak tempuh, beserta rekomendasi tindakan.

## 2. Prasyarat
Python 3.10+ dan pustaka pada `requirements.txt` (streamlit, numpy, matplotlib, pandas).

## 3. Cara Menjalankan
```bash
pip install -r requirements.txt
streamlit run src/app.py
```

## 4. Panduan Antarmuka
| Komponen | Fungsi |
|---|---|
| Mode input: Slider / Input manual | Slider membatasi nilai otomatis; Input manual menerima angka bebas dan menampilkan pesan error jika di luar rentang |
| Jam kerja (0–24), Istirahat (0–12), Jarak (0–1000 km) | Tiga masukan sistem |
| Kotak kategori berwarna | Hijau = Rendah, kuning = Sedang, merah = Tinggi |
| Skor Risiko & progress bar | Skor 0–100 hasil defuzzifikasi centroid |
| Tab Kurva Keanggotaan | Posisi nilai masukan pada setiap himpunan fuzzy |
| Tab Aturan Aktif | Aturan yang terpicu beserta kekuatan aktivasi (α) |
| Tab Decision Surface | Permukaan 3D hubungan dua variabel terhadap skor |
| Tab Evaluasi Dataset | MAE, RMSE, dan grafik target vs prediksi dari 20 kasus uji |
| Tab Basis Aturan | Seluruh 27 aturan IF-THEN |

## 5. Interpretasi Keputusan
| Kategori | Skor | Tindakan yang disarankan |
|---|---|---|
| Rendah | < 40 | Kondisi relatif aman; tetap patuhi jadwal istirahat |
| Sedang | 40 – < 70 | Waspada; sisipkan istirahat singkat, hindari menambah jam/jarak |
| Tinggi | ≥ 70 | Hentikan perjalanan, istirahat, atau ganti pengemudi |

## 6. Pesan Error
- "harus berada pada rentang ...": nilai di luar semesta, perbaiki nilainya.
- "harus berupa angka": isian bukan angka.
> Prototipe akademik, bukan standar medis atau keselamatan berkendara.
