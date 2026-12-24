"""
app.py - Antarmuka Streamlit Sistem Penilaian Risiko Kelelahan Pengemudi (Fuzzy Mamdani)

Jalankan dari folder proyek:
    streamlit run src/app.py
"""
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fuzzy_engine as fe  # noqa: E402

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET = BASE_DIR / "data" / "test_cases.csv"

st.set_page_config(
    page_title="Risiko Kelelahan Pengemudi (Fuzzy)",
    page_icon="🚛",
    layout="wide",
)

# ==========================================================
# FUNGSI BANTU
# ==========================================================


def plot_membership(var, nilai):
    """Kurva keanggotaan satu variabel input + penanda nilai masukan."""
    lo, hi = fe.DOMAIN[var]
    u = np.linspace(lo, hi, 500)
    fig, ax = plt.subplots(figsize=(4.2, 3))
    for label, fn in fe.INPUTS[var].items():
        ax.plot(u, fn(u), label=label, linewidth=2)
    ax.axvline(nilai, color="black", linestyle="--", linewidth=1.2, label="Input")
    ax.set_ylim(0, 1.05)
    ax.set_title(fe.NAMA_VARIABEL[var], fontsize=10)
    ax.set_ylabel("μ")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=7)
    fig.tight_layout()
    return fig


def plot_output(aggregate, skor):
    """Kurva output Mamdani: himpunan output, hasil agregasi, dan centroid."""
    fig, ax = plt.subplots(figsize=(7, 3.6))
    for label, fn in fe.OUTPUT_MF.items():
        ax.plot(fe.Y, fn(fe.Y), "--", alpha=0.5, label=label)
    ax.fill_between(fe.Y, aggregate, alpha=0.4, color="tab:orange", label="Hasil agregasi")
    ax.axvline(skor, color="red", linewidth=2, label=f"Centroid = {skor:.2f}")
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("Skor risiko kelelahan")
    ax.set_ylabel("μ")
    ax.set_title("Agregasi Output Mamdani & Defuzzifikasi Centroid")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    return fig


@st.cache_data(show_spinner=False)
def hitung_surface(var_x, var_y, tetap_items, resolusi):
    return fe.decision_surface(var_x, var_y, dict(tetap_items), resolusi)


@st.cache_data(show_spinner=False)
def evaluasi_dataset(path):
    df = pd.read_csv(path)
    prediksi = [
        round(fe.infer(r.jam_kerja, r.waktu_istirahat, r.jarak_tempuh)[0], 2)
        for r in df.itertuples()
    ]
    df["prediksi_fuzzy"] = prediksi
    df["error_absolut"] = (df["target_pakar"] - df["prediksi_fuzzy"]).abs().round(2)
    return df


# ==========================================================
# HEADER
# ==========================================================
st.title("🚛 Sistem Penilaian Risiko Kelelahan Pengemudi")
st.markdown(
    "Aplikasi ini memakai **Logika Fuzzy Mamdani** (AND/implikasi = MIN, agregasi = MAX, "
    "defuzzifikasi = Centroid) dengan **27 aturan IF-THEN** untuk menilai risiko kelelahan "
    "pengemudi dari jam kerja, waktu istirahat, dan jarak tempuh."
)
st.caption(
    "⚠️ Prototipe akademik. Hasil bukan standar medis atau keselamatan berkendara yang tervalidasi."
)
st.divider()

# ==========================================================
# SIDEBAR - INPUT
# ==========================================================
st.sidebar.header("⚙️ Parameter Masukan")
mode = st.sidebar.radio("Mode input", ["Slider", "Input manual"], horizontal=True)

jam = istirahat = jarak = None
if mode == "Slider":
    jam = st.sidebar.slider("⏱️ Jam kerja (jam)", 0.0, 24.0, 8.0, 0.5,
                            help="Durasi mengemudi/bekerja, 0–24 jam.")
    istirahat = st.sidebar.slider("😴 Waktu istirahat (jam)", 0.0, 12.0, 5.0, 0.5,
                                  help="Total waktu istirahat, 0–12 jam.")
    jarak = st.sidebar.slider("🛣️ Jarak tempuh (km)", 0, 1000, 500, 10,
                              help="Jarak perjalanan, 0–1000 km.")
else:
    jam = st.sidebar.number_input("Jam kerja (0–24 jam)", value=8.0, step=0.5)
    istirahat = st.sidebar.number_input("Waktu istirahat (0–12 jam)", value=5.0, step=0.5)
    jarak = st.sidebar.number_input("Jarak tempuh (0–1000 km)", value=500.0, step=10.0)

st.sidebar.markdown("**Contoh cepat:** ubah nilai di atas, hasil diperbarui otomatis.")

# ==========================================================
# VALIDASI + INFERENSI
# ==========================================================
try:
    t0 = time.perf_counter()
    hasil = fe.hitung_risiko(jam, istirahat, jarak)
    durasi_ms = (time.perf_counter() - t0) * 1000
except ValueError as err:
    st.error(f"⚠️ Input tidak valid: {err}")
    st.stop()
except RuntimeError as err:
    st.error(f"⚠️ Kesalahan inferensi: {err}")
    st.stop()
except Exception as err:  # pengaman terakhir
    st.error(f"Terjadi kesalahan komputasi: {err}")
    st.stop()

skor, kategori = hasil["skor"], hasil["kategori"]

# ==========================================================
# HASIL KEPUTUSAN
# ==========================================================
kol_hasil, kol_kurva = st.columns([1, 1.4])

with kol_hasil:
    st.subheader("📊 Hasil Keputusan")
    if kategori == "Tinggi":
        st.error(f"### Risiko Kelelahan: {kategori}")
    elif kategori == "Sedang":
        st.warning(f"### Risiko Kelelahan: {kategori}")
    else:
        st.success(f"### Risiko Kelelahan: {kategori}")

    m1, m2 = st.columns(2)
    m1.metric("Skor Risiko", f"{skor} / 100")
    m2.metric("Waktu komputasi", f"{durasi_ms:.1f} ms")
    st.progress(min(max(int(round(skor)), 0), 100))
    st.info(f"💡 **Rekomendasi:** {hasil['rekomendasi']}")

    st.markdown("**Derajat keanggotaan input:**")
    baris = []
    for var, labels in hasil["derajat"].items():
        for label, mu in labels.items():
            baris.append({"Variabel": fe.NAMA_VARIABEL[var], "Label": label, "μ": round(mu, 3)})
    df_mu = pd.DataFrame(baris)
    st.dataframe(df_mu[df_mu["μ"] > 0], hide_index=True, use_container_width=True)

with kol_kurva:
    st.subheader("📈 Agregasi Output & Centroid")
    fig = plot_output(hasil["aggregate"], skor)
    st.pyplot(fig)
    plt.close(fig)

st.divider()

# ==========================================================
# TAB VISUALISASI
# ==========================================================
tab_mf, tab_rule, tab_surf, tab_eval, tab_rb = st.tabs(
    ["Kurva Keanggotaan", "Aturan Aktif", "Decision Surface", "Evaluasi Dataset", "Basis Aturan (27)"]
)

with tab_mf:
    st.caption("Garis putus-putus hitam menunjukkan nilai masukan saat ini.")
    k1, k2, k3 = st.columns(3)
    for kolom, var, nilai in zip((k1, k2, k3), ("jam", "istirahat", "jarak"), (jam, istirahat, jarak)):
        with kolom:
            fig = plot_membership(var, float(nilai))
            st.pyplot(fig)
            plt.close(fig)

with tab_rule:
    aktif = hasil["aturan_aktif"]
    st.write(f"**{len(aktif)} aturan aktif** dari 27 aturan.")
    df_aktif = pd.DataFrame(aktif)
    df_aktif["alpha"] = df_aktif["alpha"].round(3)
    df_aktif["Aturan"] = df_aktif.apply(
        lambda r: f"IF Jam {r['jam']} AND Istirahat {r['istirahat']} "
                  f"AND Jarak {r['jarak']} THEN Risiko {r['output']}", axis=1)
    st.dataframe(df_aktif[["no", "Aturan", "alpha"]].rename(columns={"no": "R", "alpha": "α"}),
                 hide_index=True, use_container_width=True)
    fig, ax = plt.subplots(figsize=(7, max(2, 0.45 * len(df_aktif))))
    ax.barh([f"R{n:02d}" for n in df_aktif["no"]], df_aktif["alpha"], color="#1f77b4")
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("Firing strength (α)")
    ax.set_title("Tingkat Aktivasi Aturan")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with tab_surf:
    st.caption("Dua variabel divariasikan, variabel ketiga ditahan pada nilai masukan saat ini.")
    pilihan = {"Jam kerja × Waktu istirahat": ("jam", "istirahat", "jarak"),
               "Jam kerja × Jarak tempuh": ("jam", "jarak", "istirahat"),
               "Waktu istirahat × Jarak tempuh": ("istirahat", "jarak", "jam")}
    nama = st.selectbox("Pasangan variabel", list(pilihan))
    vx, vy, vtetap = pilihan[nama]
    nilai_saat_ini = {"jam": float(jam), "istirahat": float(istirahat), "jarak": float(jarak)}
    tetap = {k: nilai_saat_ini[k] for k in ("jam", "istirahat", "jarak") if k != vx and k != vy}
    # variabel yang tidak ikut divariasikan harus ada di dict `tetap`
    xs, ys, Z = hitung_surface(vx, vy, tuple(sorted(tetap.items())), 15)
    X, Yg = np.meshgrid(xs, ys)
    fig = plt.figure(figsize=(7, 5))
    ax = fig.add_subplot(111, projection="3d")
    surf = ax.plot_surface(X, Yg, Z, cmap="viridis", edgecolor="none")
    ax.set_xlabel(fe.NAMA_VARIABEL[vx])
    ax.set_ylabel(fe.NAMA_VARIABEL[vy])
    ax.set_zlabel("Skor risiko")
    ax.set_title(f"Decision Surface (tetap: {fe.NAMA_VARIABEL[vtetap]} = {nilai_saat_ini[vtetap]:g})")
    fig.colorbar(surf, shrink=0.6)
    st.pyplot(fig)
    plt.close(fig)

with tab_eval:
    if DATASET.exists():
        df_ev = evaluasi_dataset(str(DATASET))
        mae = df_ev["error_absolut"].mean()
        rmse = float(np.sqrt((df_ev["error_absolut"] ** 2).mean()))
        e1, e2, e3 = st.columns(3)
        e1.metric("Jumlah kasus uji", len(df_ev))
        e2.metric("MAE", f"{mae:.2f}")
        e3.metric("RMSE", f"{rmse:.2f}")
        st.line_chart(df_ev.set_index("id")[["target_pakar", "prediksi_fuzzy"]])
        st.dataframe(df_ev, hide_index=True, use_container_width=True)
    else:
        st.warning("Berkas data/test_cases.csv tidak ditemukan.")

with tab_rb:
    df_rb = pd.DataFrame(
        [{"R": f"R{i:02d}", "Jam Kerja": j, "Istirahat": r, "Jarak": d, "Risiko": o}
         for i, (j, r, d, o) in enumerate(fe.RULES, start=1)]
    )
    st.dataframe(df_rb, hide_index=True, use_container_width=True)

st.divider()
st.caption("Praktikum Modul 3 Logika Fuzzy — Lalu Muh Harista Gunawan (240306053), S1 Teknologi Informasi, UIN Mataram.")

