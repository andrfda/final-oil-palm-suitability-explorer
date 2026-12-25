# Laporan Audit Data — RAW SIPL (Peran A)

Tanggal audit: 5 Desember 2026
Wilayah studi: Kabupaten Ketapang, Kalimantan Barat (kode BIG 61.04)
Penyusun: M. Aditya Rahman (Peran A — Geospatial Data Engineer)

## 1. Ringkasan

Audit ini mencakup dua dataset utama penyiapan variabel target (Y), yaitu raster tutupan lahan MapBiomas tahun 2025 pada grid Kalimantan LAEA 30 m dan batas administrasi Kabupaten Ketapang dari BIG tahun 2026. Hasil crop raster terhadap batas Ketapang sejajar dengan grid induk, nilai pikselnya identik dengan sumber, dan kelengkapan datanya mendekati 100%. Kedua dataset dinyatakan layak digunakan sebagai dasar pembentukan raster Y, dengan catatan keterbatasan pada bagian 6.

## 2. Dataset tutupan lahan (variabel target Y)

| Informasi    | Keterangan                                                                                                |
| ------------ | --------------------------------------------------------------------------------------------------------- |
| Nama dataset | `mapbiomas_c5_2025_LAEA_30m.tif`; hasil crop: `data/02_interim/ketapang_c5_2025_laea30m_landcover.tif`    |
| Sumber       | MapBiomas Indonesia                                                                                       |
| Tahun data   | 2025                                                                                                      |
| Collection   | Penamaan lokal "Koleksi 5"; ID asset GEE belum terverifikasi                                              |
| Format       | GeoTIFF, 1 band, Int16, kompresi deflate, tile 256 × 256                                                  |
| CRS          | WGS 84 / Kalimantan LAEA (114E, 0N), proyeksi equal-area kustom                                           |
| Resolusi     | 30 × 30 m (grid hasil reproyeksi, nearest neighbour); resolusi asli 0,0002694945852358564° pada EPSG:4326 |
| Extent       | Window pada grid induk: kolom 4483, baris 17459, 5690 × 10118 piksel; origin (−466530, −35850) m          |
| NoData       | −9999; di dalam batas Ketapang terdapat 4 piksel NoData (0,36 ha)                                         |
| Kelengkapan  | 99,99999% piksel valid di dalam batas (33.459.756 dari 33.459.760 piksel)                                 |
| Status       | Layak digunakan                                                                                           |
| Keterbatasan | Lihat bagian 6                                                                                            |

## 3. Batas administrasi

| Informasi                     | Keterangan                                                                                                                 |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Nama dataset                  | `data/01_raw/boundaries/ketapang_big2026_kabupaten_4326.gpkg`                                                              |
| Sumber                        | Badan Informasi Geospasial (BIG), batas administrasi 2026 (METADATA `TASWIL5000020260612KABKOTA`); hasil filter kode 61.04 |
| Level                         | Kabupaten                                                                                                                  |
| CRS asli                      | EPSG:4326                                                                                                                  |
| Jumlah fitur / bagian poligon | 1 fitur / 70 bagian poligon (daratan utama dan pulau-pulau kecil)                                                          |
| Validitas geometri            | Valid; tidak ada geometri kosong; tetap valid setelah reproyeksi ke LAEA                                                   |
| Kesesuaian dengan sumber      | Selisih geometri terhadap file BIG asli 0 km² (identik)                                                                    |
| Status                        | Layak digunakan                                                                                                            |
| Catatan                       | Kolom METADATA tidak disimpan pada file hasil filter; versi sumber dicatat dalam `decision_log.md` (D-005).                |

### 3.1 Batas kecamatan

| Informasi                         | Keterangan                                                                                                                                                   |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Nama dataset                      | `data/01_raw/boundaries/ketapang_big2026_kecamatan_4326.geojson`; versi LAEA: `data/03_processed/reference_grid/ketapang_kecamatan_laea.gpkg`                |
| Sumber                            | BIG, layanan ArcGIS REST `BATAS_KECAMATAN_AR` (METADATA `TASWIL1000020260612KECAMATAN_AR`, edisi Juni 2026); query `KDPKAB='61.04'`; diunduh 5 Desember 2026 |
| Level                             | Kecamatan (TIPADM = 3)                                                                                                                                       |
| CRS asli                          | EPSG:4326                                                                                                                                                    |
| Jumlah fitur                      | 20 kecamatan; KDCPUM dan nama unik                                                                                                                           |
| Validitas geometri                | Valid; tidak ada geometri kosong                                                                                                                             |
| Kesesuaian dengan batas kabupaten | Gabungan 20 kecamatan identik dengan batas kabupaten (selisih 0 km²); tumpang tindih antarkecamatan 0 ha                                                     |
| Status                            | Layak digunakan untuk agregasi statistik per kecamatan                                                                                                       |
| Catatan                           | Field `LUASWH` berlabel "(HA)" tetapi bernilai km² dan sama dengan luas geometri; tidak digunakan untuk statistik.                                           |

## 4. Distribusi kelas tutupan lahan 2025

Sumber tabel lengkap: `outputs/tables/ketapang_c5_2025_distribusi_kelas.csv`

| Kategori                            | Piksel     | Luas (ha)    | Persentase |
| ----------------------------------- | ---------- | ------------ | ---------- |
| Total wilayah valid                 | 33.459.756 | 3.011.378,04 | 100,00     |
| Sawit (kode 35) → label 1           | 6.964.955  | 626.845,95   | 20,82      |
| Non-sawit → label 0                 | 26.241.150 | 2.361.703,50 | 78,43      |
| Perairan (kode 33) → mask (pending) | 253.651    | 22.828,59    | 0,76       |

Persentase dihitung dari jumlah piksel; selisih pembulatan ±0,01%. Luas dihitung sebagai jumlah piksel × 0,09 ha, karena proyeksi LAEA bersifat equal-area.

Jumlah kelas yang terdeteksi: 18 kelas; seluruhnya tercantum dalam legenda data sumber.

Tiga kelas terluas adalah Formasi hutan (823.206,51 ha; 27,34%), Sawit (626.845,95 ha; 20,82%), dan Tanaman tahunan (571.191,39 ha; 18,97%). Rasio sawit terhadap non-sawit sekitar 1 : 3,8.

## 5. Pemeriksaan kualitas dan anomali

| Pemeriksaan                              | Hasil                                                   | Status                 |
| ---------------------------------------- | ------------------------------------------------------- | ---------------------- |
| Kesejajaran grid crop dengan grid induk  | Origin berada tepat pada kelipatan 30 m (sisa bagi = 0) | Lolos                  |
| Kesamaan nilai piksel crop dengan sumber | Seluruh piksel valid identik dengan raster sumber       | Lolos                  |
| Kode di luar legenda                     | Tidak ditemukan                                         | Lolos                  |
| Nilai padding (kode 0)                   | Tidak ditemukan                                         | Lolos                  |
| Piksel NoData di dalam batas             | 4 piksel (0,36 ha)                                      | Lolos, dapat diabaikan |

Anomali yang dicatat:

1. Terdapat kelas non-sawit yang karakteristiknya menyerupai perkebunan, yaitu Tanaman tahunan (571.191,39 ha), Kebun kayu (59.805,90 ha), dan Karet (23.815,89 ha). Ketiganya berlabel 0, tetapi berpotensi memperoleh skor kesesuaian tinggi pada keluaran model. Hal ini perlu diperhitungkan dalam interpretasi lahan non-sawit dengan kesesuaian tinggi.
2. Legenda data ini memisahkan sejumlah kelas yang tidak terpisah pada MapBiomas Collection 4 yang digunakan dalam tugas FF, antara lain karet, kebun kayu, dan tanaman tahunan. Oleh karena itu, angka luas dari kedua sumber tidak dibandingkan secara langsung (D-002).

## 6. Keterbatasan data

1. MapBiomas merupakan produk klasifikasi citra satelit, sehingga diperlakukan sebagai data referensi, bukan ground truth lapangan. Audit ini menguji integritas dan konsistensi data, bukan akurasi tematik kelas di lapangan.
2. ID asset Google Earth Engine untuk data "Koleksi 5" belum terverifikasi. Penamaan collection mengikuti penamaan lokal pada folder sumber.
3. Label 0 berarti tidak teridentifikasi sebagai perkebunan sawit pada MapBiomas 2025, bukan berarti lahan tersebut tidak sesuai untuk sawit.
4. Kelas Hutan rawa gambut (kode 76) merepresentasikan tutupan lahan, bukan sebaran tanah gambut. Analisis gambut memerlukan data gambut tersendiri yang disiapkan oleh anggota B.

## 7. Kesimpulan dan tindak lanjut

Raster tutupan lahan MapBiomas 2025 hasil crop dan batas administrasi Kabupaten Ketapang dinyatakan layak digunakan sebagai dasar pembentukan raster target Y. Grid hasil crop sejajar dengan grid induk, nilai pikselnya identik dengan sumber, dan kelengkapan datanya mendekati 100%. Sebelum raster Y difinalisasi, terdapat beberapa hal yang masih tertunda: keputusan perlakuan kelas perairan dalam mask (P-001; A, B, C), ukuran blok spasial dan aturan buffer patch (P-002; A, C), sumber batas kecamatan (P-003; A), serta ketersediaan data variabel X untuk Ketapang (P-004; B).
