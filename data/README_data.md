# Dataset

Dokumen ini mendaftar seluruh dataset yang dipakai, lokasi penyimpanannya, dan checksum SHA-256 untuk verifikasi. Semua raster memakai grid referensi yang sama: WGS 84 / Kalimantan LAEA (114° BT, 0°), 30 m, 10.118 × 5.690 piksel, NoData raster X = −9999 (float32).

Verifikasi checksum:

```bash
sha256sum nama_file.tif          # Linux / macOS / Git Bash
certutil -hashfile nama_file.tif SHA256   # Windows
```

## 1. Disertakan di repository

| File | Isi | Ukuran (MB) | SHA-256 |
|---|---|---:|---|
| `data/01_raw/boundaries/ketapang_big2026_kabupaten_4326.gpkg` | Batas Kabupaten Ketapang, BIG 2026 (EPSG:4326) | 1,9 | `93bd91e953a5396abff8da18515be9efbb9fe1103b8637c3b64096581de83d00` |
| `data/01_raw/boundaries/ketapang_big2026_kecamatan_4326.geojson` | Batas 20 kecamatan, BIG 2026 (EPSG:4326) | 8,2 | `e9bebce3ab2d1506962d45b33a23b55ba65a45a8fc59edff07460f95f7bb9cc9` |
| `data/02_interim/ketapang_c5_2025_laea30m_landcover.tif` | Tutupan lahan MapBiomas C5 2025 pada grid LAEA 30 m (int16, NoData −9999) | 2,7 | `8eecdc35d74bcc3daa1d507548b0cebaab7e95f4f0ad6f3c7d0e187d41ca28c0` |
| `data/03_processed/mask/valid_data_mask.tif` | Mask data valid Y (uint8; 1 = valid) | 0,2 | `3c16713cbcfc5353ca3681d14e9604ee062590b15c870f0b1c79753b539cda2a` |
| `data/03_processed/reference_grid/grid_specification.json` | Spesifikasi grid referensi (CRS, transform, dimensi) | 0,0 | `5887c13033ad1f02a85b74484ff46911cb953d1204905893f3bd889873507d01` |
| `data/03_processed/reference_grid/ketapang_boundary_laea.gpkg` | Batas kabupaten pada CRS LAEA | 1,9 | `d79c6e606d5bec9ae1641cc839e3b4c739cb1edd016390ccc24c74f04dbb81c0` |
| `data/03_processed/reference_grid/ketapang_kecamatan_laea.gpkg` | Batas kecamatan pada CRS LAEA | 4,4 | `f01d855c166fc81d4663433645e194447df6ae2ca8f100326d8b61178a73884d` |
| `data/03_processed/reference_grid/reference_grid.tif` | Grid referensi (uint8; 1 = dalam wilayah) | 0,2 | `4f15862a715f764f622e2db1b73d86e5d779f7016f628820e6bfbda1293439a6` |
| `data/03_processed/splits/spatial_blocks.gpkg` | Poligon blok spasial 320 px beserta label split | 0,2 | `488447466c3c34946f47354d174a77b3b0cf105e687284391c3c148fb042a3ed` |
| `data/03_processed/splits/spatial_split.tif` | Split spasial (0 tidak dipakai, 1 train, 2 validation, 3 test, 9 buffer) | 0,3 | `7685987cbb635d979f04a0554f878c3186dad6affaf87025c2c4f6f5781e8c14` |
| `data/03_processed/target/target_oil_palm.tif` | Target Y (uint8; 1 sawit, 0 non-sawit, 255 invalid) | 0,7 | `829164a8c59dd02e3f33976e34664c4d872ae50d4dfb1ca7923e1ffad05bdbb8` |
| `data/04_received/from_B/raster_X/dry_months.tif` | X3b bulan kering (opsional, tidak dipakai model final) | 11,0 | `b9df042dc2b232c9e3f0e6f0086d657e92615fbb7dbd00656ad6a56df963e243` |
| `data/04_received/from_B/raster_X/peatland.tif` | X5 kelas gambut 0–4 | 1,3 | `1b696fb4b83a05c7c8add5d62e8609831e0aa3e4319aff8b8a2edddbf2f783e9` |
| `data/04_received/from_B/raster_X/precipitation.tif` | X3 curah hujan tahunan | 8,6 | `ef6f953736ce418e6e1f7c9e5cdc7f09c223eff174e9035a605a9422fb490aea` |
| `data/04_received/from_B/x_valid_mask.tif` | Mask data valid X (1 valid, 255 NoData) | 0,2 | `1d4dab5131ee7c3aa244c32ce1a687998e32ac853ccea0631f8382f58a4d70d9` |

## 2. Raster X dan hasil model berukuran besar

Raster X disimpan di `data/04_received/from_B/raster_X/` dan hasil run final di `outputs/rasters/`. Tabel hasil run yang sama tersedia di `data/nomill/`.

| File | Isi | Ukuran (MB) | SHA-256 |
|---|---|---:|---|
| `data/04_received/from_B/raster_X/elevation.tif` | X1 elevasi | 43,8 | `cd17c802bf01d1e963c680c63bb83b083ca297baeb7a486942768494c238a117` |
| `data/04_received/from_B/raster_X/slope.tif` | X2 kemiringan lereng | 50,2 | `975cf7f2b70666f37f71b929a0b346bf6721486167f937320542270990093e20` |
| `data/04_received/from_B/raster_X/soil_clay.tif` | X4a fraksi liat | 20,8 | `42c24ae0871eb484f773931a12904f113f8e8f167f8ba520d63c19ce5b7a3126` |
| `data/04_received/from_B/raster_X/soil_sand.tif` | X4b fraksi pasir | 20,0 | `b74e163db64a252835cda6bb297151d2a1cc4e0d266acc90e78751e70c73b0f6` |
| `data/04_received/from_B/raster_X/distance_road.tif` | X6 jarak ke jalan | 10,5 | `ca1d56ec50aa167ed0d161a39c100c13b66ecdb1fa82051025acc1fcb517bfa0` |
| `data/04_received/from_B/raster_X/distance_river.tif` | X7 jarak ke sungai | 12,0 | `ddc84ae40fdf65f8ab94609848e87af75cd1ae0568beadb83fe2ede64a3a9f6b` |
| `data/04_received/from_B/raster_X/distance_settlement.tif` | X8 jarak ke permukiman | 11,2 | `fbfa097863ad0e1d3b168a74c9e0b11e9c25627672f0ee48ac985d081e730339` |
| `data/04_received/from_B/raster_X/distance_mill.tif` | X9 jarak ke PKS (tidak dipakai model final; untuk ablation) | 7,9 | `2b09548867df7b07f144f2b5074802b78944e369d5f269f79066b7193381dd9c` |
| `outputs/rasters/oil_palm_score.tif` | Skor CNN final 0–1 (float32, NoData −9999) | 41,5 | `ce63db1620b8e07a7a79128e1a2cfd830f7ec65246a953a09092f51ec245a521` |
| `outputs/rasters/similarity_class.tif` | Kelas kemiripan (uint8; 1 Rendah, 2 Sedang, 3 Tinggi, 0 NoData) | 0,7 | `c442c00696078783acb4e1b0c3aa0fd9dbdf2f1de4fcd51fd8ec3f2ada7ed557` |
| `outputs/rasters/potential_non_oil_palm.tif` | Kandidat non-sawit (uint8; 0–2 non-sawit rendah–tinggi, 3 sawit, 255 NoData) | 1,0 | `50b048d39ecc7cf58797562e918c7deb581d102091b7018d13f1871b3ef569e2` |

**Ketelitian penyimpanan.** GitHub membatasi ukuran file 100 MB. Oleh karena itu, sembilan raster kontinu di atas disimpan dengan pembulatan ke kelipatan berikut, lalu dikompresi:

| Raster | Kelipatan | Selisih terbesar terhadap raster asli |
|---|---|---|
| Elevasi | 1/64 m | 0,008 m |
| Kemiringan lereng | 1/64 % | 0,008 % |
| Fraksi liat dan pasir | 1/128 % | 0,004 % |
| Jarak (jalan, sungai, permukiman, PKS) | 1/1024 km | 0,5 m |
| Skor CNN | 1/16384 | 0,00003 |

Pembulatan ini tidak mengubah kesimpulan. Model final yang dijalankan ulang pada 3.000 sampel uji dengan raster tersebut menghasilkan ROC-AUC 0,8008, average precision 0,4056, dan confusion matrix yang sama dengan hasil aslinya. Selisih skor terbesar per sampel adalah 0,00014. Pelatihan dan peta final memakai raster asli sebelum dibulatkan. `similarity_class.tif` dan `potential_non_oil_palm.tif` tidak dibulatkan.

## 3. Tidak disertakan (dapat direproduksi)

Data mentah berikut berukuran besar dan dapat diunduh ulang dari sumber aslinya menggunakan notebook `notebooks/B_raster_X/01_unduh_data/`:

| Data mentah | Ukuran perkiraan | Notebook |
|---|---:|---|
| Mosaik dan tile FABDEM V1-2 | ±0,5 GB | `01_X1_elevasi_FABDEM.ipynb` |
| CHIRPS v2.0 bulanan 1995–2024 | ±5 MB | `02_X3_curah_hujan_CHIRPS.ipynb` |
| SoilGrids 2.0 liat dan pasir 0–30 cm | ±14 MB | `03_X4_tekstur_SoilGrids.ipynb` |
| OpenStreetMap Kalimantan (`.osm.pbf`) dan ekstraksi jalan/sungai/permukiman | ±190 MB | `04_X6_X7_X8_OSM_jalan_sungai_permukiman.ipynb` |
| Daftar PKS (Benedict dkk., Harvard Dataverse) | ±0,3 MB | `05_X9_PKS_Trase_Dataverse.ipynb` |
| CIFOR Peat Depth V2 | ±0,4 GB | `06_X5_gambut_Kementan_CIFOR.ipynb` |
| MapBiomas Indonesia Koleksi 5 (grid asli, Kalimantan) | besar | diunduh dari platform MapBiomas Indonesia |

Hasil antara MapBiomas yang sudah dipotong ke Ketapang tersedia di `data/02_interim/`.

