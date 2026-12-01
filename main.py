
# ==========================================
# PROYEK: PETA SUHU AUSTRALIA
# Pemeriksaan dan Pemahaman Dataset
# ==========================================

import pandas as pd
from pathlib import Path

# 1. MENENTUKAN LOKASI DATASET
lokasi_file = (
    Path(__file__).parent
    / "Dataset"
    / "AustralianaverageMaxTempp.csv"
)

# 2. MEMBACA DATASET
print("=" * 60)
print("SISTEM PEMETAAN SUHU EKSTREM AUSTRALIA")
print("=" * 60)

if not lokasi_file.exists():
    print("Dataset tidak ditemukan!")
    print("Periksa kembali folder Dataset.")
    raise SystemExit

df = pd.read_csv(lokasi_file)

# 3. INFORMASI DATASET
print("\n[1] INFORMASI DATASET")
print("Jumlah baris :", df.shape[0])
print("Jumlah kolom :", df.shape[1])
print("Nama kolom   :", df.columns.tolist())

# 4. MENAMPILKAN DATA PERTAMA
print("\n[2] LIMA DATA PERTAMA")
print(df.head())

# 5. TIPE DATA
print("\n[3] TIPE DATA")
print(df.dtypes)

# 6. PEMERIKSAAN DATA KOSONG
print("\n[4] DATA KOSONG")
print(df.isnull().sum())

# 7. PEMERIKSAAN DATA DUPLIKAT
print("\n[5] DATA DUPLIKAT")
print("Jumlah duplikat:", df.duplicated().sum())

# 8. STATISTIK SUHU
print("\n[6] STATISTIK SUHU")
print(df["Temp"].describe())

# 9. JUMLAH LOKASI
print("\n[7] JUMLAH LOKASI")
print("Total lokasi:", df["name"].nunique())

# 10. RENTANG TAHUN
print("\n[8] RENTANG TAHUN")
print("Tahun awal :", df["Year"].min())
print("Tahun akhir:", df["Year"].max())

# 11. LIMA SUHU TERTINGGI
print("\n[9] LIMA SUHU TERTINGGI")
print(
    df.nlargest(5, "Temp")[
        ["name", "Year", "Temp"]
    ]
)

print("\n" + "=" * 60)
print("PEMERIKSAAN DATASET SELESAI")
print("=" * 60)

# ==========================================
# PROYEK PETA SUHU AUSTRALIA
# TAHAP 2: DATA CLEANING
# ==========================================

import pandas as pd
from pathlib import Path

# 1. LOKASI FILE
folder_proyek = Path(__file__).parent

file_dataset = (
    folder_proyek
    / "Dataset"
    / "AustralianaverageMaxTempp.csv"
)

folder_output = folder_proyek / "Output"
folder_output.mkdir(exist_ok=True)

# 2. MEMBACA DATASET
df = pd.read_csv(file_dataset)

print("=" * 55)
print("PROSES PEMBERSIHAN DATA SUHU AUSTRALIA")
print("=" * 55)

print("\nJumlah data sebelum cleaning:", len(df))

# 3. MEMASTIKAN KOLOM
kolom_wajib = [
    "lat", "long", "elev",
    "name", "Year", "Temp"
]

if not all(kolom in df.columns for kolom in kolom_wajib):
    raise ValueError("Kolom dataset tidak lengkap!")

df = df[kolom_wajib].copy()

# 4. KONVERSI TIPE DATA
kolom_numerik = [
    "lat", "long", "elev", "Year", "Temp"
]

for kolom in kolom_numerik:
    df[kolom] = pd.to_numeric(
        df[kolom], errors="coerce"
    )

df["name"] = df["name"].astype("string").str.strip()

# 5. MENGHAPUS DATA KOSONG
jumlah_sebelum = len(df)

df = df.dropna(subset=kolom_wajib)

print(
    "\nData kosong yang dihapus:",
    jumlah_sebelum - len(df)
)

# 6. MENGHAPUS DATA DUPLIKAT
duplikat = df.duplicated().sum()

df = df.drop_duplicates()

print("Data duplikat yang dihapus:", duplikat)

# 7. VALIDASI KOORDINAT
df = df[
    df["lat"].between(-90, 90)
    & df["long"].between(-180, 180)
]

# 8. VALIDASI TAHUN
df = df[
    df["Year"].between(1975, 2019)
]

df["Year"] = df["Year"].astype(int)

# 9. VALIDASI NAMA LOKASI
df = df[df["name"].str.len() > 0]

# 10. MENGURUTKAN DATA
df = df.sort_values(
    by=["name", "Year"]
).reset_index(drop=True)

# 11. MENYIMPAN DATA BERSIH
file_bersih = folder_output / "data_suhu_bersih.csv"

df.to_csv(file_bersih, index=False)

# 12. HASIL PEMBERSIHAN
print("\n" + "=" * 55)
print("HASIL DATA CLEANING")
print("=" * 55)

print("Jumlah data akhir:", len(df))
print("Jumlah kolom:", len(df.columns))
print("Jumlah lokasi:", df["name"].nunique())

print("\nData kosong:")
print(df.isnull().sum())

print("\nStatistik suhu:")
print(df["Temp"].describe())

print("\nLima data hasil cleaning:")
print(df.head())

print("\nDataset berhasil disimpan:")
print(file_bersih)

print("\nPROSES DATA CLEANING SELESAI!")

# ==========================================
# PROYEK PETA SUHU AUSTRALIA
# TAHAP 3: EXPLORATORY DATA ANALYSIS
# ==========================================

import pandas as pd
import plotly.express as px
from pathlib import Path

# 1. LOKASI DATA
folder = Path(__file__).parent
file_data = folder / "Output" / "data_suhu_bersih.csv"
folder_output = folder / "Output"

# 2. MEMBACA DATA
df = pd.read_csv(file_data)

print("=" * 60)
print("ANALISIS DATA SUHU AUSTRALIA (EDA)")
print("=" * 60)

# 3. RINGKASAN DATA
print("\n[1] RINGKASAN DATA")

print("Jumlah data:", len(df))
print("Jumlah lokasi:", df["name"].nunique())
print("Rata-rata suhu:", round(df["Temp"].mean(), 2), "°C")
print("Suhu tertinggi:", round(df["Temp"].max(), 2), "°C")
print("Suhu terendah:", round(df["Temp"].min(), 2), "°C")

# 4. DISTRIBUSI SUHU
print("\n[2] DISTRIBUSI SUHU")

fig1 = px.histogram(
    df,
    x="Temp",
    nbins=30,
    title="Distribusi Suhu Maksimum Rata-rata Australia",
    labels={"Temp": "Suhu (°C)", "count": "Jumlah Pengamatan"}
)

fig1.write_html(folder_output / "distribusi_suhu.html")

# 5. TREN SUHU TAHUNAN
print("\n[3] TREN SUHU TAHUNAN")

tren_tahunan = (
    df.groupby("Year")["Temp"]
    .mean()
    .reset_index()
)

fig2 = px.line(
    tren_tahunan,
    x="Year",
    y="Temp",
    markers=True,
    title="Tren Rata-rata Suhu Australia Tahun 1975-2019",
    labels={
        "Year": "Tahun",
        "Temp": "Rata-rata Suhu (°C)"
    }
)

fig2.write_html(folder_output / "tren_suhu_tahunan.html")

print(tren_tahunan.head())

# 6. SEPULUH LOKASI DENGAN SUHU TERTINGGI
print("\n[4] SEPULUH LOKASI TERPANAS")

lokasi_terpanas = (
    df.groupby("name")["Temp"]
    .max()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig3 = px.bar(
    lokasi_terpanas.sort_values("Temp"),
    x="Temp",
    y="name",
    orientation="h",
    title="10 Lokasi dengan Suhu Maksimum Tertinggi",
    labels={
        "name": "Nama Lokasi",
        "Temp": "Suhu Maksimum (°C)"
    }
)

fig3.write_html(folder_output / "lokasi_terpanas.html")

print(lokasi_terpanas)

# 7. PERSEBARAN SUHU GEOGRAFIS
print("\n[5] PERSEBARAN SUHU GEOGRAFIS")

suhu_lokasi = (
    df.groupby("name")
    .agg(
        lat=("lat", "first"),
        long=("long", "first"),
        Temp=("Temp", "mean")
    )
    .reset_index()
)

fig4 = px.scatter_geo(
    suhu_lokasi,
    lat="lat",
    lon="long",
    color="Temp",
    hover_name="name",
    scope="world",
    projection="natural earth",
    color_continuous_scale="YlOrRd",
    title="Persebaran Rata-rata Suhu Berdasarkan Lokasi Australia"
)

fig4.update_geos(
    lataxis_range=[-45, -9],
    lonaxis_range=[110, 155]
)

fig4.write_html(folder_output / "peta_persebaran_suhu.html")

# 8. HUBUNGAN ELEVASI DAN SUHU
print("\n[6] HUBUNGAN ELEVASI DAN SUHU")

elevasi = (
    df.groupby("name")
    .agg(
        elev=("elev", "first"),
        Temp=("Temp", "mean")
    )
    .reset_index()
)

fig5 = px.scatter(
    elevasi,
    x="elev",
    y="Temp",
    hover_name="name",
    trendline="ols",
    title="Hubungan Ketinggian Wilayah dengan Suhu",
    labels={
        "elev": "Ketinggian (meter)",
        "Temp": "Rata-rata Suhu (°C)"
    }
)

fig5.write_html(folder_output / "hubungan_elevasi_suhu.html")

# 9. SIMPAN HASIL ANALISIS
tren_tahunan.to_csv(
    folder_output / "tren_suhu_tahunan.csv",
    index=False
)

lokasi_terpanas.to_csv(
    folder_output / "10_lokasi_terpanas.csv",
    index=False
)

# 10. SELESAI
print("\n" + "=" * 60)
print("ANALISIS EDA SELESAI")
print("=" * 60)

print("5 grafik berhasil disimpan di folder Output.")
