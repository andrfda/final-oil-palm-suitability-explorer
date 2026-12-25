# Notebook Colab — Pengunduhan Data X (RAW Gerris)

Urutan jalan:
1. `00_setup_AOI` — buat bbox dari batas Ketapang (Adit) + buffer 50 km. Jalankan pertama.
2. `01_X1_elevasi_FABDEM` — elevasi (X2 lereng diturunkan dari sini di Fase 3, tidak perlu unduh).
3. `02_X3_curah_hujan_CHIRPS` — curah hujan bulanan 1995–2024.
4. `03_X4_tekstur_SoilGrids` — fraksi liat & pasir 0–30 cm.
5. `04_X6_X7_X8_OSM_jalan_sungai_permukiman` — jalan, sungai, titik permukiman dari OSM.
6. `05_X9_PKS_Trase_Dataverse` — titik PKS (Benedict dkk.).
7. `06_X5_gambut_Kementan_CIFOR` — peta gambut (Kementan unduh manual; CIFOR cadangan).
8. `07_X7_X8_RBI_BIG_cek_manual` — audit RBI setelah unduh manual.

Aturan umum:
- Semua file asli masuk ke `02_raw_data/<variabel>/` dan tercatat di `09_documentation/download_log.csv`.
- Hasil olahan (clip/mosaik/turunan) hanya disimpan setelah preview dicek dan `SIMPAN = True`.
- Reproyeksi dan penyelarasan ke reference grid Adit (`02_reference_grid/reference_grid.tif`, Kalimantan LAEA lon_0=114, 30 m) dilakukan di Fase 3, bukan di sini.
