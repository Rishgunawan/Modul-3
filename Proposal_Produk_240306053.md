# PROPOSAL PRODUK SISTEM PENDUKUNG KEPUTUSAN FUZZY

## Judul Produk: DriveSafe Fuzzy

**Sistem Pendukung Keputusan Penilaian Risiko Kelelahan Pengemudi
Berdasarkan Jam Kerja, Waktu Istirahat, dan Jarak Tempuh Menggunakan
Logika Fuzzy**

**Nama produk:** DriveSafe Fuzzy\
**Bidang:** Teknologi Informasi -- Transportasi dan Keselamatan\
**Metode:** Fuzzy Inference System (FIS) Mamdani\
**Defuzzifikasi:** Centroid\
**Platform:** Aplikasi web menggunakan Streamlit\
**Bahasa pemrograman:** Python

------------------------------------------------------------------------

## 1. Latar Belakang dan Problem Statement

Kelelahan pengemudi merupakan salah satu faktor yang dapat memengaruhi
keselamatan selama perjalanan. Pengemudi yang bekerja dalam waktu lama,
memiliki waktu istirahat yang kurang, dan menempuh jarak perjalanan yang
jauh berpotensi mengalami peningkatan kelelahan.

Permasalahan ini tidak selalu dapat ditentukan menggunakan batas nilai
yang bersifat tegas. Sebagai contoh, pengemudi yang bekerja selama 5 jam
dan 6 jam tidak selalu memiliki perbedaan kondisi yang signifikan.
Begitu pula dengan waktu istirahat dan jarak tempuh. Oleh karena itu,
diperlukan pendekatan yang mampu menangani kondisi yang memiliki batas
tidak tegas.

Logika Boolean biasa memiliki keterbatasan karena keputusan hanya
didasarkan pada kondisi benar atau salah. Logika fuzzy dapat
merepresentasikan kondisi secara bertahap melalui derajat keanggotaan
antara 0 sampai 1.

DriveSafe Fuzzy dirancang sebagai aplikasi sistem pendukung keputusan
yang mengolah tiga variabel input, yaitu jam kerja, waktu istirahat, dan
jarak tempuh. Ketiga variabel tersebut diproses menggunakan metode
Mamdani untuk menghasilkan nilai risiko kelelahan dalam bentuk angka dan
kategori Rendah, Sedang, atau Tinggi.

### 1.1 Rumusan Masalah

1.  Bagaimana menentukan tingkat risiko kelelahan pengemudi berdasarkan
    jam kerja, waktu istirahat, dan jarak tempuh?
2.  Bagaimana menerapkan logika fuzzy untuk mengolah variabel yang
    memiliki batas tidak tegas?
3.  Bagaimana merancang aplikasi web yang dapat menampilkan hasil
    perhitungan dan interpretasi risiko secara mudah dipahami?

### 1.2 Tujuan Produk

1.  Merancang sistem pendukung keputusan untuk memperkirakan risiko
    kelelahan pengemudi.
2.  Menerapkan metode Fuzzy Mamdani dengan tiga variabel input dan satu
    variabel output.
3.  Menampilkan hasil perhitungan dalam bentuk nilai numerik, kategori,
    grafik, dan rekomendasi.
4.  Mengembangkan sistem dengan arsitektur modular agar mudah diuji dan
    dikembangkan.

### 1.3 Target Pengguna

-   Perusahaan transportasi.
-   Pengelola armada kendaraan.
-   Pengemudi kendaraan.
-   Petugas keselamatan dan operasional transportasi.

**Batasan sistem:** DriveSafe Fuzzy menghasilkan estimasi risiko
berdasarkan tiga variabel yang digunakan. Hasilnya bukan diagnosis medis
dan tidak menggantikan pemeriksaan kondisi fisik pengemudi maupun
ketentuan keselamatan kerja.

------------------------------------------------------------------------

## 2. Spesifikasi Variabel Sistem

Sistem menggunakan tiga variabel input dan satu variabel output. Setiap
variabel memiliki semesta pembicaraan dan tiga himpunan fuzzy.

### 2.1 Variabel Input 1: Jam Kerja

-   Nama variabel: Jam Kerja
-   Satuan: Jam
-   Semesta pembicaraan: \[0, 12\]
-   Himpunan linguistik: Singkat, Sedang, Lama

  Himpunan   Jenis fungsi keanggotaan   Parameter
  ---------- -------------------------- -----------------
  Singkat    Trapesium                  (0, 0, 2, 5)
  Sedang     Segitiga                   (3, 6, 9)
  Lama       Trapesium                  (7, 10, 12, 12)

Interpretasi: Semakin lama pengemudi bekerja, semakin besar potensi
risiko kelelahan.

### 2.2 Variabel Input 2: Waktu Istirahat

-   Nama variabel: Waktu Istirahat
-   Satuan: Jam
-   Semesta pembicaraan: \[0, 4\]
-   Himpunan linguistik: Kurang, Cukup, Lama

  Himpunan   Jenis fungsi keanggotaan   Parameter
  ---------- -------------------------- ------------------
  Kurang     Trapesium                  (0, 0, 0.5, 1.5)
  Cukup      Segitiga                   (1, 2, 3)
  Lama       Trapesium                  (2.5, 3.5, 4, 4)

Interpretasi: Semakin sedikit waktu istirahat, semakin besar potensi
risiko kelelahan.

### 2.3 Variabel Input 3: Jarak Tempuh

-   Nama variabel: Jarak Tempuh
-   Satuan: Kilometer (km)
-   Semesta pembicaraan: \[0, 500\]
-   Himpunan linguistik: Dekat, Sedang, Jauh

  Himpunan   Jenis fungsi keanggotaan   Parameter
  ---------- -------------------------- ----------------------
  Dekat      Trapesium                  (0, 0, 50, 150)
  Sedang     Segitiga                   (100, 250, 400)
  Jauh       Trapesium                  (300, 425, 500, 500)

Interpretasi: Semakin jauh jarak perjalanan, semakin besar potensi
kelelahan pengemudi.

### 2.4 Variabel Output: Risiko Kelelahan

-   Nama variabel: Risiko Kelelahan
-   Satuan: Persentase (%)
-   Semesta pembicaraan: \[0, 100\]
-   Himpunan linguistik: Rendah, Sedang, Tinggi

  Himpunan   Jenis fungsi keanggotaan   Parameter
  ---------- -------------------------- --------------------
  Rendah     Trapesium                  (0, 0, 20, 45)
  Sedang     Segitiga                   (35, 50, 65)
  Tinggi     Trapesium                  (55, 80, 100, 100)

Nilai output merupakan nilai crisp pada rentang 0--100 yang diperoleh
melalui defuzzifikasi. Kategori akhir ditentukan dengan
menginterpretasikan nilai tersebut terhadap fungsi keanggotaan output,
bukan hanya menggunakan batas angka yang dibuat secara sembarang.

### 2.5 Ketentuan Domain dan Validasi

Sistem hanya menerima nilai input dalam domain berikut:

  Variabel            Nilai minimum   Nilai maksimum
  ----------------- --------------- ----------------
  Jam Kerja                   0 jam           12 jam
  Waktu Istirahat             0 jam            4 jam
  Jarak Tempuh                 0 km           500 km

Nilai di luar domain harus ditolak atau diminta untuk diperbaiki oleh
pengguna. Data pengujian pada praktikum berikutnya juga harus mengikuti
batas tersebut. Nilai jam kerja di atas 12 jam dan jarak tempuh di atas
500 km tidak boleh langsung dimasukkan ke mesin inferensi dengan domain
saat ini.

------------------------------------------------------------------------

## 3. Rancangan Basis Aturan (Rule Base)

Sistem menggunakan 27 aturan fuzzy yang diperoleh dari kombinasi tiga
himpunan pada masing-masing variabel input.

Jumlah aturan:

\[ 3 `\times 3`{=tex} `\times 3`{=tex} = 27 `\text{ aturan}`{=tex} \]

Penyusunan aturan didasarkan pada prinsip berikut:

1.  Jam kerja yang semakin lama cenderung meningkatkan risiko.
2.  Waktu istirahat yang semakin kurang cenderung meningkatkan risiko.
3.  Jarak tempuh yang semakin jauh cenderung meningkatkan risiko.

### 3.1 Matriks Aturan untuk Jarak Tempuh Dekat

  Jam Kerja   Istirahat Kurang   Istirahat Cukup   Istirahat Lama
  ----------- ------------------ ----------------- ----------------
  Singkat     Sedang             Rendah            Rendah
  Sedang      Sedang             Sedang            Rendah
  Lama        Tinggi             Sedang            Sedang

### 3.2 Matriks Aturan untuk Jarak Tempuh Sedang

  Jam Kerja   Istirahat Kurang   Istirahat Cukup   Istirahat Lama
  ----------- ------------------ ----------------- ----------------
  Singkat     Sedang             Sedang            Rendah
  Sedang      Tinggi             Sedang            Sedang
  Lama        Tinggi             Tinggi            Sedang

### 3.3 Matriks Aturan untuk Jarak Tempuh Jauh

  Jam Kerja   Istirahat Kurang   Istirahat Cukup   Istirahat Lama
  ----------- ------------------ ----------------- ----------------
  Singkat     Tinggi             Sedang            Sedang
  Sedang      Tinggi             Tinggi            Sedang
  Lama        Tinggi             Tinggi            Tinggi

### 3.4 Contoh Penulisan Aturan IF-THEN

-   R1: IF Jam Kerja Singkat AND Istirahat Kurang AND Jarak Dekat THEN
    Risiko Sedang.
-   R2: IF Jam Kerja Singkat AND Istirahat Cukup AND Jarak Dekat THEN
    Risiko Rendah.
-   R3: IF Jam Kerja Lama AND Istirahat Kurang AND Jarak Jauh THEN
    Risiko Tinggi.

Seluruh 27 kombinasi mengikuti matriks aturan pada bagian sebelumnya.
Operator AND yang digunakan dalam evaluasi aturan adalah Minimum.

**Catatan:** Matriks ini merupakan rancangan awal berbasis penalaran
heuristik. Aturan perlu dievaluasi melalui pengujian dan, jika
memungkinkan, dikonsultasikan dengan ahli keselamatan transportasi atau
dibandingkan dengan data lapangan. Sistem tidak boleh dianggap sebagai
alat ukur medis atau penentu kelayakan pengemudi untuk bekerja.

------------------------------------------------------------------------

## 4. Metode Inferensi dan Defuzzifikasi

Metode inferensi yang digunakan adalah **Fuzzy Inference System
Mamdani**, sedangkan metode defuzzifikasi yang digunakan adalah
**Centroid**.

### 4.1 Alasan Pemilihan Metode Mamdani

1.  Aturan dapat ditulis menggunakan bahasa IF-THEN yang mudah dipahami.
2.  Cocok untuk permasalahan yang memiliki ketidakpastian dan batas
    kategori yang tidak tegas.
3.  Mendukung penggabungan beberapa variabel input.
4.  Menghasilkan keluaran berupa himpunan fuzzy yang dapat diubah
    menjadi nilai numerik.

### 4.2 Tahapan Inferensi

1.  **Fuzzifikasi:** Mengubah nilai input menjadi derajat keanggotaan
    pada setiap himpunan fuzzy.
2.  **Evaluasi aturan:** Menghitung kekuatan aktivasi aturan menggunakan
    operator AND (Minimum).
3.  **Implikasi:** Memotong fungsi keanggotaan output sesuai nilai
    firing strength menggunakan metode Minimum.
4.  **Agregasi:** Menggabungkan seluruh keluaran aturan menggunakan
    operator Maximum.
5.  **Defuzzifikasi:** Mengubah hasil agregasi menjadi nilai crisp
    menggunakan metode Centroid.

### 4.3 Rumus Defuzzifikasi Centroid

\[ Z\^\*=`\frac{\int z\mu(z)\,dz}{\int \mu(z)\,dz}`{=tex} \]

Keterangan:

-   (Z\^\*) = nilai crisp hasil defuzzifikasi.
-   \(z\) = variabel output.
-   (`\mu`{=tex}(z)) = derajat keanggotaan hasil agregasi.

Untuk implementasi numerik menggunakan Python, integral dapat dihampiri
dengan perhitungan diskrit pada titik-titik domain output.

------------------------------------------------------------------------

## 5. Rencana Arsitektur Perangkat Lunak

Sistem dirancang menggunakan arsitektur modular, yaitu memisahkan mesin
inferensi fuzzy (*Core Engine*) dari antarmuka pengguna (*User
Interface*). Pemisahan ini bertujuan agar proses perhitungan dapat diuji
dan dikembangkan tanpa bergantung pada tampilan aplikasi.

### 5.1 Diagram Alur Sistem

``` mermaid
flowchart TD
    A[Pengguna] --> B[Antarmuka Streamlit]
    B --> C[Input Jam Kerja]
    B --> D[Input Waktu Istirahat]
    B --> E[Input Jarak Tempuh]
    C --> F[Validasi Input]
    D --> F
    E --> F
    F --> G[Fuzzy Engine]
    G --> H[Fuzzifikasi]
    H --> I[Evaluasi 27 Aturan]
    I --> J[Agregasi]
    J --> K[Defuzzifikasi Centroid]
    K --> L[Nilai Risiko Kelelahan]
    L --> M[Visualisasi dan Rekomendasi]
    M --> N[Hasil Ditampilkan]
```

### 5.2 Rencana Implementasi Antarmuka Streamlit

Antarmuka aplikasi direncanakan memiliki beberapa komponen berikut.

  Komponen                Fungsi
  ----------------------- -----------------------------------------------
  Dashboard               Menampilkan informasi dan penjelasan aplikasi
  Input Jam Kerja         Memasukkan durasi kerja pengemudi
  Input Waktu Istirahat   Memasukkan lama waktu istirahat
  Input Jarak Tempuh      Memasukkan jarak perjalanan
  Tombol Proses           Menjalankan perhitungan fuzzy
  Hasil Prediksi          Menampilkan nilai dan kategori risiko
  Grafik Fuzzy            Menampilkan fungsi keanggotaan
  Rekomendasi             Menampilkan saran sesuai hasil estimasi

### 5.3 Teknologi yang Digunakan

-   **Python:** Bahasa pemrograman utama.
-   **Streamlit:** Membuat antarmuka aplikasi web.
-   **NumPy:** Mendukung operasi numerik dan perhitungan fuzzy.
-   **Matplotlib:** Membuat grafik fungsi keanggotaan dan hasil
    inferensi.
-   **Pandas:** Mengolah dataset pengujian.

### 5.4 Struktur Folder Proyek

``` text
Modul-3/
│
├── Proposal_Produk_240306013.md
│
├── src/
│   ├── __init__.py
│   ├── fuzzy_engine.py
│   └── app.py
│
└── data/
    └── test_cases.csv
```

Keterangan:

-   `Proposal_Produk_240306013.md`: Dokumen spesifikasi produk.
-   `src/__init__.py`: Penanda direktori sebagai package Python.
-   `src/fuzzy_engine.py`: Menyimpan fungsi keanggotaan, basis aturan,
    proses inferensi, dan defuzzifikasi.
-   `src/app.py`: Menyimpan kode antarmuka Streamlit.
-   `data/test_cases.csv`: Menyimpan data pengujian sistem.

------------------------------------------------------------------------

## 6. Analisis Kebutuhan Sistem

### 6.1 Kebutuhan Fungsional (*Functional Requirements*)

1.  Sistem dapat menerima tiga nilai input dari pengguna atau dataset.
2.  Sistem dapat memvalidasi nilai input berdasarkan domain variabel.
3.  Sistem dapat menghitung derajat keanggotaan fuzzy.
4.  Sistem dapat mengevaluasi 27 aturan fuzzy.
5.  Sistem dapat melakukan implikasi dan agregasi hasil aturan.
6.  Sistem dapat melakukan defuzzifikasi menggunakan metode Centroid.
7.  Sistem dapat menampilkan hasil risiko dalam bentuk angka dan
    kategori.
8.  Sistem dapat menampilkan grafik fungsi keanggotaan dan rekomendasi.

### 6.2 Kebutuhan Non-Fungsional (*Non-Functional Requirements*)

1.  **Performance:** Proses inferensi ditargetkan selesai kurang dari
    satu detik pada lingkungan pengujian normal.
2.  **Usability:** Antarmuka mudah digunakan oleh pengguna tanpa
    pengetahuan khusus mengenai logika fuzzy.
3.  **Modularity:** Mesin fuzzy dan antarmuka dipisahkan dalam berkas
    berbeda.
4.  **Reliability:** Sistem melakukan validasi terhadap seluruh nilai
    input.
5.  **Maintainability:** Basis aturan dan fungsi keanggotaan dapat
    diperbarui tanpa mengubah keseluruhan aplikasi.

------------------------------------------------------------------------

## 7. Rencana Pengujian Produk

Pengujian direncanakan untuk memastikan mesin fuzzy dapat memproses
input, menghasilkan nilai output, dan menampilkan interpretasi yang
sesuai.

Contoh skenario pengujian awal:

  -----------------------------------------------------------------------
             No.      Jam Kerja      Istirahat     Jarak (km) Tujuan
                          (jam)          (jam)                Pengujian
  -------------- -------------- -------------- -------------- -----------
               1              2              3             50 Kondisi
                                                              kerja
                                                              singkat,
                                                              istirahat
                                                              lama, jarak
                                                              dekat

               2              6              2            250 Kondisi
                                                              menengah

               3              8              1            400 Jam kerja
                                                              lama,
                                                              istirahat
                                                              kurang,
                                                              jarak
                                                              sedang

               4             10              1            450 Kondisi
                                                              dengan
                                                              potensi
                                                              risiko
                                                              tinggi

               5             12            0.5            500 Menguji
                                                              batas
                                                              maksimum
                                                              domain
                                                              input
  -----------------------------------------------------------------------

Pengujian tersebut merupakan contoh data uji, bukan hasil prediksi yang
sudah diperoleh. Nilai output dan kategori akan ditentukan setelah mesin
fuzzy diimplementasikan dan dijalankan.

Aspek yang diuji meliputi:

1.  Validasi input pada batas minimum dan maksimum.
2.  Perhitungan derajat keanggotaan setiap variabel.
3.  Aktivasi aturan fuzzy.
4.  Hasil agregasi dan defuzzifikasi.
5.  Kesesuaian tampilan hasil pada aplikasi.
6.  Penanganan input di luar domain.

------------------------------------------------------------------------

## 8. Kesimpulan Proposal

DriveSafe Fuzzy merupakan rancangan sistem pendukung keputusan yang
memanfaatkan logika fuzzy untuk memperkirakan risiko kelelahan pengemudi
berdasarkan jam kerja, waktu istirahat, dan jarak tempuh.

Penggunaan metode Mamdani memungkinkan sistem memproses berbagai kondisi
yang tidak dapat ditentukan secara tegas menggunakan logika Boolean.
Dengan 27 aturan fuzzy, sistem dirancang untuk menghasilkan penilaian
risiko yang fleksibel berdasarkan kombinasi ketiga variabel input.

Arsitektur modular menggunakan Python dan Streamlit dirancang agar
sistem dapat dikembangkan menjadi aplikasi web yang memiliki antarmuka
sederhana, proses perhitungan terpisah, serta visualisasi hasil yang
mudah dipahami. Hasil sistem merupakan estimasi pendukung keputusan dan
tetap memerlukan evaluasi menggunakan data serta pengetahuan ahli.

------------------------------------------------------------------------

## 9. Jawaban Pertanyaan Analisis

### 1. Mengapa tahap analisis kebutuhan dan formulasi masalah menjadi penentu terbesar keberhasilan sebuah sistem fuzzy?

Tahap analisis kebutuhan dan formulasi masalah menjadi penentu karena
pada tahap ini ditentukan masalah yang akan diselesaikan, variabel
input, variabel output, domain, serta hubungan antarvariabel. Kesalahan
dalam menentukan variabel atau domain dapat menyebabkan hasil inferensi
tidak sesuai dengan kondisi nyata. Oleh karena itu, analisis kebutuhan
menjadi dasar bagi seluruh proses pengembangan sistem fuzzy.

### 2. Bagaimana cara menguji apakah variabel input yang dipilih benar-benar relevan dan independen terhadap variabel output?

Relevansi variabel dapat diuji melalui studi literatur, observasi,
wawancara dengan ahli, serta analisis data. Pengaruh setiap variabel
terhadap output dapat diperiksa dengan mengubah satu variabel sementara
variabel lainnya dipertahankan. Selanjutnya, hasilnya dibandingkan untuk
melihat apakah perubahan input memberikan pengaruh yang masuk akal
terhadap output.

Variabel input tidak harus saling independen secara statistik. Namun,
setiap variabel sebaiknya memberikan informasi yang berguna dan tidak
sekadar mengulang informasi variabel lainnya. Hubungan antarvariabel
juga perlu diperiksa agar tidak terjadi penghitungan pengaruh yang
berlebihan.

### 3. Apa keuntungan arsitektur modular (`fuzzy_engine.py` terpisah dari `app.py`) dibandingkan menuliskan seluruh kode dalam satu file skrip?

Arsitektur modular memisahkan proses perhitungan fuzzy dari tampilan
aplikasi. `fuzzy_engine.py` berisi fungsi keanggotaan, basis aturan,
inferensi, dan defuzzifikasi, sedangkan `app.py` berisi komponen
antarmuka Streamlit.

Pemisahan tersebut membuat kode lebih mudah dipahami, diuji, diperbaiki,
dan dikembangkan. Jika terjadi kesalahan pada mesin fuzzy, perbaikan
dapat dilakukan pada `fuzzy_engine.py` tanpa harus mengubah keseluruhan
antarmuka. Selain itu, mesin fuzzy dapat digunakan kembali pada aplikasi
lain.

------------------------------------------------------------------------

## 10. Referensi

1.  Materi Praktikum Logika Fuzzy Modul 1 dan Modul 2.
2.  Dokumentasi resmi Python: https://docs.python.org/3/
3.  Dokumentasi resmi Streamlit: https://docs.streamlit.io/
4.  Dokumentasi NumPy: https://numpy.org/doc/
5.  Dokumentasi Matplotlib: https://matplotlib.org/stable/
6.  Dokumentasi Pandas: https://pandas.pydata.org/docs/
