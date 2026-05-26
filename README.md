# 📦 Supply Chain Analytics Dashboard

Aplikasi visualisasi data interaktif berbasis **Streamlit** untuk mengeksplorasi dataset supply chain secara mendalam menggunakan berbagai teknik statistik deskriptif.

---

## 🖼️ Tampilan Aplikasi

```
┌─────────────────────────────────────────────────────────────┐
│  📦 Supply Chain Data Visualization                         │
│  Analisis statistik deskriptif · 1000 records               │
├──────────────┬──────────────────────────────────────────────┤
│              │  ┌────────┐ ┌────────┐ ┌────────┐ ┌───────┐ │
│  SIDEBAR     │  │Avg Rev │ │Products│ │Defect %│ │  Cost │ │
│              │  └────────┘ └────────┘ └────────┘ └───────┘ │
│  🎯 Pilih    │                                              │
│  Visualisasi │         [ Chart Area ]                       │
│              │                                              │
│  Filter      │                                              │
│  - Product   │                                              │
│  - Location  │                                              │
└──────────────┴──────────────────────────────────────────────┘
```

---

## 📋 Daftar Isi

- [Fitur](#-fitur)
- [Struktur Proyek](#-struktur-proyek)
- [Persyaratan Sistem](#-persyaratan-sistem)
- [Instalasi](#-instalasi)
- [Cara Menjalankan](#-cara-menjalankan)
- [Panduan Visualisasi](#-panduan-visualisasi)
- [Dataset](#-dataset)
- [Teknologi](#-teknologi)

---

## ✨ Fitur

### 9 Jenis Visualisasi Interaktif

| # | Visualisasi | Keterangan |
|---|-------------|------------|
| 1 | 📊 **Overview Dashboard** | Ringkasan statistik + multi-chart dalam satu halaman |
| 2 | 📈 **Bar Chart** | Vertikal/horizontal, error bar, grouped bar |
| 3 | 📉 **Histogram** | KDE overlay, normal distribution fit, ringkasan statistik |
| 4 | 🔵 **Scatter Plot** | Regression line, color-by category, pair plot matrix |
| 5 | 🥧 **Pie Chart** | Mode donut, explode slice, perbandingan horizontal bar |
| 6 | 📦 **Box Plot** | Violin overlay, swarm plot, tabel statistik per kelompok |
| 7 | 🌡️ **Heatmap Korelasi** | Pearson/Spearman/Kendall, clustermap, top correlated pairs |
| 8 | 🌐 **3D Plot** | Scatter, Surface, Wireframe, Bar3D dengan kontrol rotasi |
| 9 | ⚡ **Live Plot** | Animasi real-time Line/Area/Step dengan progress bar |

### Fitur Tambahan
- 🎛️ **Filter global** — Filter data by Product Type & Location di sidebar
- 🎨 **Dark theme** — UI gelap yang konsisten di seluruh chart
- 📐 **Kontrol per chart** — Setiap visualisasi punya panel kustomisasi sendiri
- 📋 **Tabel statistik** — Ringkasan numerik otomatis di bawah tiap chart

---

## 📁 Struktur Proyek

```
supply-chain-dashboard/
│
├── app.py                          # Aplikasi Streamlit utama
├── supply_chain_dataset_1000.csv   # Dataset supply chain
├── requirements.txt                # Dependensi Python
└── README.md                       # Dokumentasi ini
```

---

## 💻 Persyaratan Sistem

- **Python** 3.9 atau lebih baru
- **pip** (Python package manager)
- RAM minimal 512 MB
- Browser modern (Chrome, Firefox, Edge, Safari)

---

## 🚀 Instalasi

### 1. Clone / Download proyek

```bash
# Jika menggunakan git
git clone <url-repo>
cd supply-chain-dashboard

# Atau ekstrak ZIP yang sudah diunduh
```

### 2. Buat virtual environment (disarankan)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependensi

```bash
pip install -r requirements.txt
```

---

## ▶️ Cara Menjalankan

```bash
streamlit run app.py
```

Aplikasi akan otomatis terbuka di browser pada alamat:
```
http://localhost:8501
```

> **Catatan:** Pastikan file `supply_chain_dataset_1000.csv` berada di folder yang **sama** dengan `app.py`.

### Opsi tambahan

```bash
# Jalankan di port berbeda
streamlit run app.py --server.port 8080

# Jalankan tanpa membuka browser otomatis
streamlit run app.py --server.headless true

# Akses dari jaringan lokal
streamlit run app.py --server.address 0.0.0.0
```

---

## 📊 Panduan Visualisasi

### 📊 Overview Dashboard
Menampilkan ringkasan menyeluruh dataset dalam satu halaman:
- Tab **Ringkasan Statistik** — tabel `describe()` semua kolom numerik
- Tab **Multi-Chart Overview** — 6 chart sekaligus: bar, histogram, pie, box, scatter, heatmap

### 📈 Bar Chart
Bandingkan nilai antar kategori:
- Pilih kolom kategori (X) dan numerik (Y)
- Fungsi agregasi: `mean`, `sum`, `median`, atau `count`
- Toggle error bar untuk melihat standar deviasi
- Grouped bar otomatis ditampilkan di bawah (Revenue × Product × Demographics)

### 📉 Histogram
Lihat distribusi frekuensi satu variabel:
- Atur jumlah bins (10–80)
- Overlay KDE (Kernel Density Estimation)
- Fit distribusi normal (membutuhkan scipy)
- Kelompokkan berdasarkan Product Type
- Garis vertikal otomatis untuk Mean & Median

### 🔵 Scatter Plot
Eksplorasi hubungan dua variabel:
- Warnai titik berdasarkan kolom kategorikal atau numerik
- Ukuran titik proporsional dengan kolom ketiga
- Regresi linear dengan nilai slope
- Nilai korelasi Pearson ditampilkan di judul
- Pair plot (scatter matrix) untuk beberapa variabel sekaligus

### 🥧 Pie Chart
Visualisasi proporsi:
- Mode **Pie** atau **Donut** (menampilkan total di tengah)
- Explode otomatis untuk slice terbesar
- Bar chart horizontal pendamping untuk perbandingan mudah

### 📦 Box Plot
Distribusi dan deteksi outlier:
- Overlay **Violin Plot** untuk melihat bentuk distribusi
- Overlay **Swarm Plot** untuk titik data individual
- Tabel statistik (Q1, Q2, Q3, min, max) per kelompok

### 🌡️ Heatmap Korelasi
Matriks korelasi antar variabel:
- Metode: **Pearson** (linear), **Spearman** (rank), **Kendall** (ordinal)
- Pilihan berbagai color map
- Mode **Clustermap** untuk mengelompokkan variabel yang berkorelasi
- Tabel 10 pasangan korelasi tertinggi

### 🌐 3D Plot
Visualisasi tiga dimensi:
- **Scatter 3D** — titik data individual
- **Surface** — permukaan kontinu (interpolasi griddata)
- **Wireframe** — kerangka permukaan
- **Bar3D** — batang 3D per kategori
- Kontrol rotasi: **Elevasi** (vertikal) dan **Azimut** (horizontal)

### ⚡ Live Plot
Animasi streaming real-time:
- Tipe: **Line**, **Area**, atau **Step**
- Atur kecepatan animasi (100–1000 ms)
- Window size: jumlah titik yang ditampilkan sekaligus
- Progress bar di bawah chart
- Tombol **▶ Mulai** dan **⏹ Stop**

---

## 🗃️ Dataset

**File:** `supply_chain_dataset_1000.csv`
**Ukuran:** 1.000 baris × 24 kolom

### Kolom Dataset

| Kolom | Tipe | Keterangan |
|-------|------|------------|
| `Product type` | Kategori | Jenis produk (Clothing, Food, Automotive, Electronics, Furniture) |
| `SKU` | Teks | Kode unik produk |
| `Price` | Numerik | Harga produk |
| `Availability` | Numerik | Ketersediaan stok |
| `Number of products sold` | Numerik | Jumlah produk terjual |
| `Revenue generated` | Numerik | Total pendapatan |
| `Customer demographics` | Kategori | Segmen pelanggan (Senior, Youth, Adult) |
| `Stock levels` | Numerik | Level stok saat ini |
| `Lead times` | Numerik | Waktu tunggu (hari) |
| `Order quantities` | Numerik | Jumlah per pesanan |
| `Shipping times` | Numerik | Waktu pengiriman (hari) |
| `Shipping carriers` | Kategori | Jasa pengiriman (Local Courier, UPS, FedEx, DHL) |
| `Shipping costs` | Numerik | Biaya pengiriman |
| `Supplier name` | Kategori | Nama supplier (A–D) |
| `Location` | Kategori | Lokasi (Germany, India, USA, Brazil, China) |
| `Lead time` | Numerik | Lead time supplier |
| `Production volumes` | Numerik | Volume produksi |
| `Manufacturing lead time` | Numerik | Lead time manufaktur |
| `Manufacturing costs` | Numerik | Biaya manufaktur |
| `Inspection results` | Kategori | Hasil inspeksi (Pass/Fail) |
| `Defect rates` | Numerik | Tingkat cacat (%) |
| `Transportation modes` | Kategori | Moda transportasi (Sea, Air, Road, Rail) |
| `Routes` | Kategori | Rute pengiriman (A–D) |
| `Costs` | Numerik | Total biaya rantai pasok |

---

## 🛠️ Teknologi

| Library | Versi | Kegunaan |
|---------|-------|----------|
| [Streamlit](https://streamlit.io) | 1.57.0 | Framework aplikasi web interaktif |
| [Pandas](https://pandas.pydata.org) | 3.0.2 | Manipulasi dan analisis data |
| [NumPy](https://numpy.org) | 2.4.4 | Komputasi numerik |
| [Matplotlib](https://matplotlib.org) | 3.10.8 | Visualisasi dasar & 3D plotting |
| [Seaborn](https://seaborn.pydata.org) | 0.13.2 | Visualisasi statistik tingkat lanjut |
| [SciPy](https://scipy.org) | 1.17.1 | Statistik (distribusi normal, interpolasi) |
| [Plotly](https://plotly.com) | 6.7.0 | Visualisasi interaktif (tersedia untuk pengembangan) |

---

## 🐛 Troubleshooting

**Error: `ModuleNotFoundError`**
```bash
pip install -r requirements.txt
```

**Error: `FileNotFoundError: supply_chain_dataset_1000.csv`**
Pastikan file CSV ada di direktori yang sama dengan `app.py`:
```
app.py
supply_chain_dataset_1000.csv   ← harus ada di sini
```

**Live Plot berjalan lambat**
Naikkan nilai slider kecepatan atau kecilkan window size di panel kontrol.

**3D Plot terlihat datar**
Gunakan slider **Elevasi** dan **Azimut** untuk memutar sudut pandang.

---

## 📄 Lisensi

Proyek ini bersifat open-source untuk keperluan pembelajaran dan demonstrasi.
