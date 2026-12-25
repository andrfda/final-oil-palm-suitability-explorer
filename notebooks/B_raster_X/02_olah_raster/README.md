# Notebook Fase 3 — Penyiapan raster X (Gerris)

Urutan: 11 → 12 → 13 → 14 → 15 → 16 (11–15 boleh urutan bebas, 16 terakhir).
Semua notebook membaca data dari `02_raw_data/` (Gerris) dan `reference_grid.tif` (Adit).

Keputusan metodologi ada di sel konfigurasi (sel ke-2) tiap notebook — kalau diubah, ubah sama di semua notebook:
- `JALAN_KELAS` (default: jalan utama trunk–tertiary), `BUAT_VARIAN_JALAN`
- `SUNGAI_KELAS` (default: river), `PERMUKIMAN_KELAS` (default: village, town, city)
- `PKS_CUTOFF` (default: 2025), `TEKSTUR_RESAMPLING` (default: bilinear)

Output: `04_processed/raster_X/*.tif` (float32, NoData -9999, grid identik reference grid),
`x_valid_mask.tif`, dan di `09_documentation/`: `data_dictionary_X.csv`, `korelasi_spearman_X.csv`, `fase3_config.json`.
