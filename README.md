# Oil Palm Suitability Explorer — CNN Kelapa Sawit Kabupaten Ketapang

**Pemodelan kemiripan lahan dengan perkebunan kelapa sawit eksisting menggunakan 2D-CNN berbasis patch, Kabupaten Ketapang, Kalimantan Barat, tahun referensi 2025.**

Tugas RAW mata kuliah Sistem Informasi Perencanaan Lanjut (SIPL), Departemen Perencanaan Wilayah dan Kota, Institut Teknologi Sepuluh Nopember, 2026.

- **WebGIS:** https://andrfda.github.io/assist-oil-palm-suitability-explorer/
- **Repository:** https://github.com/andrfda/assist-oil-palm-suitability-explorer
- **Dataset:** seluruh raster yang digunakan tersedia di repository ini (daftar lengkap di [`data/README_data.md`](data/README_data.md))

> Skor model menunjukkan tingkat kemiripan karakteristik suatu piksel dengan perkebunan sawit eksisting menurut CNN. Skor bukan probabilitas alih fungsi lahan, bukan penilaian kesesuaian agronomis, dan bukan dasar legal pembukaan lahan.

---

## 1. Pertanyaan penelitian

| RQ | Pertanyaan | Output |
|---|---|---|
| RQ1 | Bagaimana distribusi spasial kemiripan lahan terhadap sawit eksisting? | Peta skor 0–1 dan tiga kelas kemiripan |
| RQ2 | Kriteria apa yang paling berkontribusi terhadap performa CNN? | Permutation feature importance |
| RQ3 | Di mana lahan non-sawit yang memiliki skor kemiripan tinggi? | Peta kandidat dan luas per kecamatan |

## 2. Data

| Kode | Variabel | Sumber | Satuan |
|---|---|---|---|
| Y | Sawit (1) / non-sawit (0) | MapBiomas Indonesia Koleksi 5, tahun 2025, kelas 35 = sawit; kelas 33 (air) dan NoData dikeluarkan | biner |
| X1 | Elevasi | FABDEM V1-2 (Hawker dkk., 2022) | m dpl |
| X2 | Kemiringan lereng | Turunan X1, algoritma Horn 3×3 | % |
| X3 | Curah hujan tahunan | CHIRPS v2.0, rerata 1995–2024 | mm/tahun |
| X4a, X4b | Fraksi liat dan pasir | SoilGrids 2.0, rerata tertimbang 0–30 cm | % |
| X5 | Kelas gambut 0–4 | CIFOR Peat Depth V2 (Gumbricht dkk., 2017) | kelas |
| X6 | Jarak ke jalan | OpenStreetMap (trunk–tertiary) | km |
| X7 | Jarak ke sungai | OpenStreetMap (`waterway=river`) | km |
| X8 | Jarak ke permukiman | OpenStreetMap (`place` = village/town/city) | km |
| Batas wilayah | Kabupaten dan 20 kecamatan | BIG, batas administrasi 2026 | — |

Jarak ke pabrik kelapa sawit (X9, Benedict dkk.) disiapkan tetapi **tidak dipakai dalam model final**. Lokasi PKS umumnya mengikuti keberadaan kebun, sehingga variabel ini bersifat sirkular terhadap target Y (lihat `docs/A/decision_log.md`). Raster X9 disimpan untuk keperluan perbandingan (ablation).

Seluruh raster memakai grid referensi yang sama: **WGS 84 / Kalimantan LAEA (114° BT, 0°), resolusi 30 m (0,09 ha per piksel), 10.118 × 5.690 piksel**. Proyeksi equal-area dipakai agar perhitungan luas akurat.

## 3. Metodologi singkat

1. **Penyiapan data (A):** grid referensi, target Y, mask data valid, dan pembagian spasial berbasis blok 320 piksel (9,6 km) dengan buffer 16 piksel, stratifikasi menurut proporsi sawit, rasio 70/15/15 (train/validation/test).
2. **Penyiapan kriteria X (B):** pengunduhan data mentah, harmonisasi ke grid referensi, dan pemeriksaan kesesuaian grid serta mask X.
3. **Pemodelan CNN (C):** patch 15 × 15 piksel (450 × 450 m), 13 kanal (8 kanal kontinu + 5 kanal one-hot gambut), arsitektur Conv16–Conv32–Flatten–Dense32, BCEWithLogits + Adam (learning rate 0,001; weight decay 1e-4), early stopping pada validation loss. Sampel train seimbang 3.000 per kelas; validation dan test masing-masing 3.000 sampel dengan proporsi alami. Random Forest piksel pusat dipakai sebagai pembanding.
4. **Analisis hasil:** ambang kelas ditetapkan dari validation; test hanya dipakai untuk melaporkan kinerja. Model terpilih diterapkan ke seluruh piksel valid untuk menghasilkan peta skor.
5. **WebGIS (D):** visualisasi peta skor, kelas, kandidat lahan, dan variabel menggunakan HTML/CSS/JavaScript dan Leaflet, dipublikasikan melalui GitHub Pages.

Penjelasan bergambar tersedia di situs: [Data & Variables](https://andrfda.github.io/assist-oil-palm-suitability-explorer/variables.html) memuat pengolahan setiap variabel, dan [Methodology](https://andrfda.github.io/assist-oil-palm-suitability-explorer/methodology.html) memuat cara kerja CNN pada piksel contoh.

## 4. Ringkasan hasil (run `cnn_noMill_patch15_seed42`)

| Model | ROC-AUC test | Average precision test | F1 test |
|---|---|---|---|
| CNN (patch 15×15) | 0,801 | 0,406 | 0,523 |
| Random Forest (piksel pusat) | 0,810 | 0,438 | 0,552 |

- Prevalensi sawit pada test 0,211 (nilai average precision model acak ≈ 0,21).
- Tiga kriteria dengan kontribusi terbesar (penurunan ROC-AUC validation): elevasi (0,156), curah hujan (0,096), fraksi pasir (0,072).
- Luas kelas kemiripan: Rendah 1.970.260 ha (66,7%), Sedang 745.761 ha (25,2%), Tinggi 237.782 ha (8,1%).
- Lahan non-sawit dengan kemiripan tinggi: 77.847 ha. Kecamatan dengan luas terbesar: Kendawangan, Nanga Tayap, Simpang Hulu.
- Hasil berasal dari satu seed dan satu pembagian spasial. Kelas Tinggi belum monoton pada data test (lihat `data/nomill/rq1_cek_kelas_test.csv`).

Semua tabel hasil tersedia di `data/nomill/`.

## 5. Struktur repository

```
├── index.html, *.html, css/, js/, assets/   WebGIS (GitHub Pages)
├── data/
│   ├── 01_raw/boundaries/       batas kabupaten dan kecamatan BIG 2026
│   ├── 02_interim/              tutupan lahan MapBiomas C5 2025 pada grid LAEA 30 m
│   ├── 03_processed/            grid referensi, target Y, mask, split spasial
│   ├── 04_received/from_B/      mask X dan seluruh raster X (X1–X9)
│   ├── nomill/                  hasil model final (evaluasi, importance, kelas, luas)
│   └── README_data.md           daftar lengkap dataset, ukuran, dan SHA-256
├── notebooks/
│   ├── A_data_engineering/      00–07: grid, target, mask, split, validasi dataset
│   ├── B_raster_X/              01_unduh_data dan 02_olah_raster
│   └── C_cnn/                   notebook CNN final (tanpa PKS)
├── src/                         modul bantu (env_setup.py)
├── config/project.yaml          konfigurasi proyek
├── docs/
│   ├── A/                       decision log, data dictionary, manifest, laporan audit data
│   └── B/                       kamus data X, konfigurasi, korelasi Spearman, log unduhan
└── outputs/
    ├── tables/                  tabel QA dataset
    └── rasters/                 peta skor, kelas kemiripan, dan lahan non-sawit
```

## 6. Cara mereproduksi

**Lingkungan:** Python 3.12 dengan `numpy`, `pandas`, `rasterio`, `geopandas`, `scipy`, `scikit-learn`, `matplotlib`, `pyyaml`, `tqdm`; PyTorch untuk notebook CNN.

1. **Dataset A (sudah tersedia di repo).** Notebook `notebooks/A_data_engineering/03`–`07` dapat dijalankan langsung dari folder tersebut. Notebook `02` dan `04` memerlukan data mentah MapBiomas C5 yang tidak disertakan; hasil antaranya disediakan di `data/02_interim/`.
2. **Raster X.** Seluruh raster X sudah tersedia di `data/04_received/from_B/raster_X/`. Untuk membangun ulang dari data mentah, jalankan `notebooks/B_raster_X/01_unduh_data` lalu `02_olah_raster`. Notebook B disusun untuk Google Colab dengan struktur folder Google Drive proyek; sesuaikan variabel path di sel awal.
3. **CNN.** Buka `notebooks/C_cnn/CNN_Sawit_Ketapang_noMill.ipynb` di Google Colab (runtime GPU), unggah ZIP berisi file yang tercantum di sel pertama notebook, lalu jalankan semua sel. Parameter hanya diubah di Bagian 2.
4. **Verifikasi.** Bandingkan SHA-256 file dengan tabel di `data/README_data.md`.

## 7. Keterbatasan

- Label Y berasal dari MapBiomas (data rujukan, bukan ground truth lapangan); non-sawit tidak sama dengan tidak sesuai.
- Raster CHIRPS (±5,5 km) dan SoilGrids (250 m) lebih kasar dari grid 30 m; curah hujan dapat berperan sebagai penanda lokasi.
- Skor tidak terkalibrasi karena training memakai sampel seimbang 50:50.
- Kandidat lahan non-sawit belum dikurangi kawasan hutan, kawasan lindung, dan gambut dalam.
- Evaluasi berasal dari satu seed dan satu pembagian spasial; spatial cross-validation dan validasi temporal direkomendasikan.

## 8. Tim

| Nama | NRP | Peran |
|---|---|---|
| M. Aditya Rahman | 5015231081 | A — Geospatial Data Engineer |
| Agtilla Eka Ramadhani | 5015231025 | A — Geospatial Data Engineer |
| Gerriscka Rivandani | 5015231029 | B — Spatial Criteria Analyst |
| Dita Tya Amanda | 5015231026 | B — Spatial Criteria Analyst |
| Ramdlan Hanafi | 5015231104 | C — Deep Learning Engineer |
| Andre Pernanda Hutabarat | 5015231039 | C — Deep Learning Engineer |
| A. Rifda Yuni Artika | 5015231046 | D — WebGIS dan pelaporan |
| Indira Ariq Hutomo | 5015231174 | D — WebGIS dan pelaporan |

Dosen pengampu: Rivan Aji Wahyu Dyan Syafitri, S.PWK., M.Ars.

## 9. Sumber data

Setiap dataset tunduk pada lisensi dan ketentuan atribusi dari penyedianya. Periksa halaman lisensi masing-masing sebelum menggunakan ulang data.

- MapBiomas Indonesia, Koleksi 5 — https://mapbiomas.nusantara.earth
- Hawker, L. dkk. (2022). FABDEM V1-2 — https://data.bris.ac.uk/data/dataset/s5hqmjcdj8yo2ibzi9b4ew3sn
- Funk, C. dkk. (2015). CHIRPS v2.0 — https://www.chc.ucsb.edu/data/chirps
- Poggio, L. dkk. (2021). SoilGrids 2.0 — https://soilgrids.org
- Gumbricht, T. dkk. (2017). CIFOR Tropical and Subtropical Peat Depth V2 — https://data.cifor.org
- OpenStreetMap contributors — https://www.openstreetmap.org/copyright
- Benedict, J. J. dkk. Indonesian palm oil mills (Harvard Dataverse) — https://doi.org/10.7910/DVN/SMPITC
- Badan Informasi Geospasial, batas administrasi 2026 — https://geoservices.big.go.id
