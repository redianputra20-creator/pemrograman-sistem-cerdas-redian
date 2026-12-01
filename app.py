
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =====================================
# KONFIGURASI APLIKASI
# =====================================

st.set_page_config(
    page_title="Peta Suhu Australia",
    page_icon="🌡️",
    layout="wide"
)

# =====================================
# DESAIN
# =====================================

st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

h1, h2, h3 {
    color: #17365D;
}

[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E5EAF2;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# MEMBACA DATASET
# =====================================

BASE_DIR = Path(__file__).parent

DATA_PATH = (
    BASE_DIR / "Output" / "data_suhu_bersih.csv"
)

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

try:
    df = load_data()
except Exception as e:
    st.error(f"Gagal membaca dataset: {e}")
    st.stop()

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("🌡️ Peta Suhu Australia")

menu = st.sidebar.radio(
    "Navigasi Menu",
    [
        "Dashboard",
        "Peta Persebaran Suhu",
        "Analisis Suhu",
        "Lokasi Terpanas",
        "Data Pengamatan"
    ]
)

st.sidebar.divider()

st.sidebar.caption(
    "Sistem Pemetaan Wilayah dengan Suhu Ekstrem di Australia"
)

# =====================================
# DASHBOARD
# =====================================

if menu == "Dashboard":

    st.title("🌡️ Dashboard Peta Suhu Australia")

    st.write(
        "Informasi dan analisis suhu maksimum rata-rata "
        "berdasarkan 112 lokasi pengamatan di Australia."
    )

    # Statistik
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Pengamatan",
        f"{len(df):,}"
    )

    col2.metric(
        "Jumlah Lokasi",
        f"{df['name'].nunique()}"
    )

    col3.metric(
        "Rata-rata Suhu",
        f"{df['Temp'].mean():.2f} °C"
    )

    col4.metric(
        "Suhu Tertinggi",
        f"{df['Temp'].max():.2f} °C"
    )

    st.divider()

    # Tren suhu
    st.subheader("Tren Rata-rata Suhu Tahunan")

    tren = (
        df.groupby("Year")["Temp"]
        .mean()
        .reset_index()
    )

    fig = px.line(
        tren,
        x="Year",
        y="Temp",
        markers=True,
        title="Perubahan Rata-rata Suhu Australia",
        labels={
            "Year": "Tahun",
            "Temp": "Suhu (°C)"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Top lokasi
    st.subheader("10 Lokasi dengan Suhu Tertinggi")

    top = (
        df.groupby("name")["Temp"]
        .max()
        .nlargest(10)
        .reset_index()
    )

    fig = px.bar(
        top.sort_values("Temp"),
        x="Temp",
        y="name",
        orientation="h",
        color="Temp",
        color_continuous_scale="YlOrRd",
        labels={
            "name": "Lokasi",
            "Temp": "Suhu (°C)"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================
# PETA PERSEBARAN SUHU
# =====================================

elif menu == "Peta Persebaran Suhu":

    st.title("🗺️ Peta Persebaran Suhu Australia")

    tahun = st.selectbox(
        "Pilih Tahun",
        sorted(df["Year"].unique(), reverse=True)
    )

    data_peta = df[df["Year"] == tahun].copy()

    fig = px.scatter_geo(
        data_peta,
        lat="lat",
        lon="long",
        color="Temp",
        hover_name="name",
        size="Temp",
        color_continuous_scale="YlOrRd",
        scope="world",
        projection="natural earth",
        title=f"Persebaran Suhu Australia Tahun {tahun}",
        labels={"Temp": "Suhu (°C)"}
    )

    fig.update_geos(
        lataxis_range=[-45, -9],
        lonaxis_range=[110, 155],
        showland=True,
        landcolor="#E8E8E8"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Warna dan ukuran titik menunjukkan nilai suhu "
        "maksimum rata-rata pada lokasi pengamatan."
    )

# =====================================
# ANALISIS SUHU
# =====================================

elif menu == "Analisis Suhu":

    st.title("📊 Analisis Suhu Australia")

    fig = px.histogram(
        df,
        x="Temp",
        nbins=30,
        title="Distribusi Suhu Australia",
        labels={"Temp": "Suhu (°C)"}
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    fig = px.scatter(
        df,
        x="elev",
        y="Temp",
        color="Temp",
        hover_name="name",
        color_continuous_scale="YlOrRd",
        title="Hubungan Ketinggian dan Suhu",
        labels={
            "elev": "Ketinggian (meter)",
            "Temp": "Suhu (°C)"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================
# LOKASI TERPANAS
# =====================================

elif menu == "Lokasi Terpanas":

    st.title("🔥 Daftar Lokasi Terpanas")

    top = (
        df.groupby("name")
        .agg(
            Suhu_Tertinggi=("Temp", "max"),
            Tahun=("Temp", lambda x: df.loc[x.index, "Year"].iloc[x.argmax()])
        )
        .reset_index()
        .sort_values(
            "Suhu_Tertinggi",
            ascending=False
        )
    )

    st.dataframe(
        top,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Cari Lokasi")

    pencarian = st.text_input(
        "Masukkan nama lokasi"
    )

    if pencarian:
        hasil = top[
            top["name"].str.contains(
                pencarian,
                case=False,
                na=False
            )
        ]

        st.dataframe(
            hasil,
            use_container_width=True,
            hide_index=True
        )

# =====================================
# DATA PENGAMATAN
# =====================================

elif menu == "Data Pengamatan":

    st.title("📋 Data Pengamatan Suhu")

    tahun = st.selectbox(
        "Filter Tahun",
        ["Semua"] + sorted(
            df["Year"].unique().tolist()
        )
    )

    data_tampil = df.copy()

    if tahun != "Semua":
        data_tampil = data_tampil[
            data_tampil["Year"] == tahun
        ]

    st.write(
        f"Total data: {len(data_tampil):,}"
    )

    st.dataframe(
        data_tampil,
        use_container_width=True,
        hide_index=True
    )

    csv = data_tampil.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Unduh Data CSV",
        data=csv,
        file_name="data_pengamatan_suhu.csv",
        mime="text/csv"
    )

# =====================================
# FOOTER
# =====================================

st.sidebar.divider()
st.sidebar.caption("Peta Suhu Australia | 1975–2019")