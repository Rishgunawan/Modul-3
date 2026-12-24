"""
fuzzy_engine.py 
===============
Mesin inferensi Fuzzy Mamdani untuk Sistem Penilaian Risiko Kelelahan Pengemudi.

Model ini dilanjutkan dari Asesmen Modul 2 (parameter fungsi keanggotaan,
27 aturan, operator MIN-MAX, defuzzifikasi centroid TIDAK diubah) sehingga
hasil numerik konsisten dengan laporan Modul 2.

Modul ini murni logika (tanpa Streamlit) agar dapat diuji secara mandiri.
"""

from itertools import product

import numpy as np

# ==========================================================
# 1. FUNGSI KEANGGOTAAN
# ==========================================================


def trimf(x, a, b, c):
    """Fungsi keanggotaan segitiga (a, b, c)."""
    x = np.asarray(x, dtype=float)
    y = np.zeros_like(x, dtype=float)

    if a == b:
        y = np.where(x <= b, 1.0, y)
    else:
        y = np.where((x > a) & (x < b), (x - a) / (b - a), y)

    y = np.where(x == b, 1.0, y)

    if b == c:
        y = np.where(x >= b, 1.0, y)
    else:
        y = np.where((x > b) & (x < c), (c - x) / (c - b), y)

    return np.clip(y, 0.0, 1.0)


def trapmf(x, a, b, c, d):
    """Fungsi keanggotaan trapesium (a, b, c, d), termasuk left/right shoulder."""
    x = np.asarray(x, dtype=float)
    y = np.zeros_like(x, dtype=float)

    y = np.where((x >= b) & (x <= c), 1.0, y)

    if a == b:
        y = np.where(x <= b, 1.0, y)
    else:
        y = np.where((x > a) & (x < b), (x - a) / (b - a), y)

    if c == d:
        y = np.where(x >= c, 1.0, y)
    else:
        y = np.where((x > c) & (x < d), (d - x) / (d - c), y)

    return np.clip(y, 0.0, 1.0)


# ==========================================================
# 2. VARIABEL LINGUISTIK (sesuai Asesmen Modul 2)
# ==========================================================

DOMAIN = {
    "jam": (0.0, 24.0),
    "istirahat": (0.0, 12.0),
    "jarak": (0.0, 1000.0),
}

NAMA_VARIABEL = {
    "jam": "Jam Kerja (jam)",
    "istirahat": "Waktu Istirahat (jam)",
    "jarak": "Jarak Tempuh (km)",
}

INPUTS = {
    "jam": {
        "Singkat": lambda x: trapmf(x, 0, 0, 2, 6),
        "Sedang": lambda x: trimf(x, 4, 8, 12),
        "Lama": lambda x: trapmf(x, 10, 14, 24, 24),
    },
    "istirahat": {
        "Kurang": lambda x: trapmf(x, 0, 0, 1, 3),
        "Cukup": lambda x: trimf(x, 2, 5, 8),
        "Lama": lambda x: trapmf(x, 7, 10, 12, 12),
    },
    "jarak": {
        "Dekat": lambda x: trapmf(x, 0, 0, 100, 300),
        "Sedang": lambda x: trimf(x, 200, 500, 800),
        "Jauh": lambda x: trapmf(x, 600, 850, 1000, 1000),
    },
}

Y = np.linspace(0.0, 100.0, 1001)

OUTPUT_MF = {
    "Rendah": lambda y: trapmf(y, 0, 0, 20, 45),
    "Sedang": lambda y: trimf(y, 25, 50, 75),
    "Tinggi": lambda y: trapmf(y, 55, 80, 100, 100),
}

# ==========================================================
# 3. BASIS ATURAN (3 x 3 x 3 = 27 aturan)
# ==========================================================

_H_SEV = {"Singkat": 0, "Sedang": 1, "Lama": 2}
_R_SEV = {"Kurang": 2, "Cukup": 1, "Lama": 0}
_D_SEV = {"Dekat": 0, "Sedang": 1, "Jauh": 2}


def consequent(jam_label, rest_label, distance_label):
    """Konsekuen aturan berdasarkan total skor tingkat keparahan."""
    skor = _H_SEV[jam_label] + _R_SEV[rest_label] + _D_SEV[distance_label]
    if skor <= 1:
        return "Rendah"
    if skor <= 3:
        return "Sedang"
    return "Tinggi"


RULES = [
    (jam, rest, dist, consequent(jam, rest, dist))
    for jam, rest, dist in product(
        INPUTS["jam"], INPUTS["istirahat"], INPUTS["jarak"]
    )
]

# ==========================================================
# 4. VALIDASI INPUT & FUZZIFIKASI
# ==========================================================


def validate_inputs(jam, istirahat, jarak):
    """Validasi tipe dan rentang semesta. Melempar ValueError jika tidak valid."""
    nilai = {"jam": jam, "istirahat": istirahat, "jarak": jarak}
    hasil = {}

    for nama, value in nilai.items():
        try:
            angka = float(value)
        except (TypeError, ValueError):
            raise ValueError(f"Input {NAMA_VARIABEL[nama]} harus berupa angka.")

        if np.isnan(angka) or np.isinf(angka):
            raise ValueError(f"Input {NAMA_VARIABEL[nama]} tidak boleh NaN/tak hingga.")

        minimum, maximum = DOMAIN[nama]
        if not minimum <= angka <= maximum:
            raise ValueError(
                f"Input {NAMA_VARIABEL[nama]} harus berada pada rentang "
                f"{minimum:g} sampai {maximum:g}."
            )
        hasil[nama] = angka

    return hasil["jam"], hasil["istirahat"], hasil["jarak"]


def fuzzify(value, fuzzy_sets):
    """Derajat keanggotaan nilai crisp pada setiap label linguistik."""
    return {
        label: float(np.asarray(fn(np.array([value])))[0])
        for label, fn in fuzzy_sets.items()
    }


# ==========================================================
# 5. MESIN INFERENSI MAMDANI + DEFUZZIFIKASI CENTROID
# ==========================================================


def infer(jam, istirahat, jarak):
    """
    Inferensi Mamdani (AND=MIN, implikasi=MIN, agregasi=MAX, defuzzifikasi=centroid).

    Return
    ------
    skor : float
        Nilai crisp risiko kelelahan (0-100).
    aggregate : np.ndarray
        Kurva hasil agregasi pada semesta output Y.
    aturan_aktif : list[dict]
        Aturan dengan alpha > 0.
    derajat : dict
        Derajat keanggotaan semua input per label.
    """
    jam, istirahat, jarak = validate_inputs(jam, istirahat, jarak)

    mu_jam = fuzzify(jam, INPUTS["jam"])
    mu_rest = fuzzify(istirahat, INPUTS["istirahat"])
    mu_jarak = fuzzify(jarak, INPUTS["jarak"])

    aggregate = np.zeros_like(Y, dtype=float)
    aturan_aktif = []

    for nomor, (j, r, d, out) in enumerate(RULES, start=1):
        alpha = min(mu_jam[j], mu_rest[r], mu_jarak[d])
        if alpha > 0:
            implied = np.minimum(alpha, OUTPUT_MF[out](Y))
            aggregate = np.maximum(aggregate, implied)
            aturan_aktif.append(
                {"no": nomor, "jam": j, "istirahat": r, "jarak": d,
                 "output": out, "alpha": alpha}
            )

    penyebut = float(np.sum(aggregate))
    if penyebut <= 0:
        raise RuntimeError(
            "Tidak ada aturan aktif. Periksa cakupan fungsi keanggotaan."
        )

    skor = float(np.sum(Y * aggregate) / penyebut)
    derajat = {"jam": mu_jam, "istirahat": mu_rest, "jarak": mu_jarak}
    return skor, aggregate, aturan_aktif, derajat


# ==========================================================
# 6. KATEGORI & REKOMENDASI
# ==========================================================

REKOMENDASI = {
    "Rendah": "Kondisi pengemudi relatif aman. Tetap patuhi jadwal istirahat rutin.",
    "Sedang": "Waspada. Sisipkan istirahat singkat dan hindari menambah jam/jarak tempuh.",
    "Tinggi": "Risiko tinggi. Hentikan perjalanan, istirahat cukup, atau lakukan pergantian pengemudi.",
}


def risk_category(skor):
    """Batas kategori pelaporan (sesuai Asesmen Modul 2)."""
    if skor < 40:
        return "Rendah"
    if skor < 70:
        return "Sedang"
    return "Tinggi"


def hitung_risiko(jam, istirahat, jarak):
    """Antarmuka utama untuk aplikasi: kembalikan dict hasil lengkap."""
    skor, aggregate, aturan_aktif, derajat = infer(jam, istirahat, jarak)
    kategori = risk_category(skor)
    return {
        "skor": round(skor, 2),
        "kategori": kategori,
        "rekomendasi": REKOMENDASI[kategori],
        "aggregate": aggregate,
        "aturan_aktif": aturan_aktif,
        "derajat": derajat,
    }


# ==========================================================
# 7. DECISION SURFACE
# ==========================================================


def decision_surface(var_x, var_y, tetap, resolusi=15):
    """
    Hitung permukaan keputusan skor risiko untuk dua variabel input,
    variabel ketiga ditahan konstan (dict `tetap`).
    """
    xs = np.linspace(*DOMAIN[var_x], resolusi)
    ys = np.linspace(*DOMAIN[var_y], resolusi)
    Z = np.zeros((resolusi, resolusi))
    for i, yv in enumerate(ys):
        for k, xv in enumerate(xs):
            nilai = dict(tetap)
            nilai[var_x] = xv
            nilai[var_y] = yv
            Z[i, k] = infer(nilai["jam"], nilai["istirahat"], nilai["jarak"])[0]
    return xs, ys, Z
