import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Load Data ---
uploaded_file = "data_simulasi_50_siswa_20_soal.xlsx"
df = pd.read_excel(uploaded_file)

# Judul Dashboard
st.title("📊 Dashboard Analisis Hasil Belajar Siswa")

# --- Statistik Umum ---
st.header("Statistik Umum")
st.write("Jumlah siswa:", df.shape[0])
st.write("Jumlah soal:", df.shape[1])

# Hitung rata-rata per soal
mean_per_soal = df.mean()

# Hitung rata-rata per siswa
mean_per_siswa = df.mean(axis=1)

# --- Visualisasi Rata-rata Per Soal ---
st.subheader("Rata-rata Nilai per Soal")
fig, ax = plt.subplots(figsize=(10,5))
sns.barplot(x=mean_per_soal.index, y=mean_per_soal.values, ax=ax, palette="viridis")
ax.set_ylabel("Rata-rata Skor")
ax.set_xlabel("Soal")
ax.set_title("Distribusi Rata-rata Skor per Soal")
st.pyplot(fig)

# --- Distribusi Nilai Siswa ---
st.subheader("Distribusi Rata-rata Nilai Siswa")
fig2, ax2 = plt.subplots(figsize=(8,5))
sns.histplot(mean_per_siswa, bins=10, kde=True, color="blue", ax=ax2)
ax2.set_xlabel("Rata-rata Skor Siswa")
ax2.set_ylabel("Jumlah Siswa")
ax2.set_title("Distribusi Rata-rata Skor Siswa")
st.pyplot(fig2)

# --- Tabel Data ---
st.subheader("Data Nilai Siswa")
st.dataframe(df)

# --- Analisis Soal Tersulit & Termudah ---
st.subheader("Soal Tersulit & Termudah")
soal_tersulit = mean_per_soal.idxmin()
soal_termudah = mean_per_soal.idxmax()
st.write(f"Soal tersulit: **{soal_tersulit}** dengan rata-rata {mean_per_soal.min():.2f}")
st.write(f"Soal termudah: **{soal_termudah}** dengan rata-rata {mean_per_soal.max():.2f}")
