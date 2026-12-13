# PROPOSAL PRODUK SISTEM PENDUKUNG KEPUTUSAN FUZZY
## Judul Produk: FatigueGuard — Penilaian Risiko Kelelahan Pengemudi Berbasis Fuzzy Mamdani

**Nama:** Lalu Muh Harista Gunawan | **NIM:** 240306053 | **Prodi:** S1 Teknologi Informasi, UIN Mataram

### 1. Latar Belakang & Problem Statement
- **Masalah nyata:** Kelelahan pengemudi dipengaruhi banyak faktor sekaligus, yaitu lamanya bekerja, cukup tidaknya istirahat, dan jauhnya perjalanan. Penilaian manual cenderung subjektif dan tidak konsisten.
- **Mengapa logika Boolean/aturan kaku kurang optimal:** Aturan ambang tegas, misalnya "jam kerja > 8 jam = berisiko", memperlakukan 7,9 jam dan 8,1 jam secara berbeda drastis, padahal kondisi pengemudinya hampir sama. Batas "lama" atau "cukup" bersifat bertahap, sehingga cocok dimodelkan dengan himpunan fuzzy.
- **Target pengguna:** pengelola armada/transportasi, petugas operasional, dan pengemudi yang ingin menilai kelayakan perjalanan secara cepat.
- **Batasan masalah:** prototipe akademik dengan 3 variabel input; bukan alat diagnosis medis atau standar keselamatan yang tervalidasi.

### 2. Spesifikasi Variabel Sistem
| Variabel | Jenis | Satuan | Semesta | Label & Kurva |
|---|---|---|---|---|
| Jam Kerja | Input 1 | jam | 0–24 | Singkat: trapesium (0,0,2,6); Sedang: segitiga (4,8,12); Lama: trapesium (10,14,24,24) |
| Waktu Istirahat | Input 2 | jam | 0–12 | Kurang: trapesium (0,0,1,3); Cukup: segitiga (2,5,8); Lama: trapesium (7,10,12,12) |
| Jarak Tempuh | Input 3 | km | 0–1000 | Dekat: trapesium (0,0,100,300); Sedang: segitiga (200,500,800); Jauh: trapesium (600,850,1000,1000) |
| Risiko Kelelahan | Output | skor | 0–100 | Rendah: trapesium (0,0,20,45); Sedang: segitiga (25,50,75); Tinggi: trapesium (55,80,100,100) |

### 3. Rancangan Basis Aturan (3 × 3 × 3 = 27 aturan)
Prinsip: makin lama jam kerja ↑ risiko, makin lama istirahat ↓ risiko, makin jauh jarak ↑ risiko. Setiap label diberi skor keparahan (Jam: Singkat 0, Sedang 1, Lama 2; Istirahat: Kurang 2, Cukup 1, Lama 0; Jarak: Dekat 0, Sedang 1, Jauh 2). Total ≤ 1 → Rendah; 2–3 → Sedang; > 3 → Tinggi.

| Jam | Istirahat \ Jarak | Dekat | Sedang | Jauh |
|---|---|:-:|:-:|:-:|
| **Singkat** | Kurang | Sedang | Sedang | Tinggi |
| | Cukup | Rendah | Sedang | Sedang |
| | Lama | Rendah | Rendah | Sedang |
| **Sedang** | Kurang | Sedang | Tinggi | Tinggi |
| | Cukup | Sedang | Sedang | Tinggi |
| | Lama | Rendah | Sedang | Sedang |
| **Lama** | Kurang | Tinggi | Tinggi | Tinggi |
| | Cukup | Sedang | Tinggi | Tinggi |
| | Lama | Sedang | Sedang | Tinggi |

### 4. Metode Inferensi & Defuzzifikasi
**Mamdani** (AND = MIN, implikasi = MIN, agregasi = MAX, defuzzifikasi = Centroid). Alasan: (1) aturan IF-THEN linguistik mudah dijelaskan kepada pengguna non-teknis; (2) output berupa himpunan fuzzy sehingga proses implikasi dan agregasi dapat divisualisasikan; (3) centroid menghasilkan satu skor numerik yang halus untuk dikategorikan; (4) sesuai untuk prototipe akademik yang tahapannya perlu didemonstrasikan. Kategori pelaporan: skor < 40 Rendah, 40 – < 70 Sedang, ≥ 70 Tinggi.

### 5. Rencana Arsitektur Perangkat Lunak
```mermaid
graph TD
    A[Pengguna / Dataset CSV] -->|Jam, Istirahat, Jarak| B(UI Streamlit - src/app.py)
    B -->|Validasi rentang semesta| C(Fuzzy Engine - src/fuzzy_engine.py)
    C -->|Fuzzifikasi| D[Fungsi Keanggotaan]
    C -->|Evaluasi 27 aturan| E[Rule Base]
    C -->|Implikasi, Agregasi, Centroid| F[Skor Risiko]
    F -->|Skor, kategori, rekomendasi, grafik| B
    B --> G[Dashboard Pengguna]
```
- **UI:** Streamlit (slider + input manual, badge kategori, progress bar, kurva keanggotaan, agregasi output, aturan aktif, decision surface, evaluasi dataset).
- **Perubahan dari rencana Modul 2:** Modul 2 merencanakan Flask + HTML; Modul 3 mewajibkan Streamlit, sehingga implementasi memakai Streamlit.
- **Kebutuhan non-fungsional:** waktu inferensi < 1 detik (terukur ±0,2 ms/kasus), kode modular terpisah (`fuzzy_engine.py` vs `app.py`).
