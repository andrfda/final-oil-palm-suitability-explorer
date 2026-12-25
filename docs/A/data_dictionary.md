# Data Dictionary — RAW SIPL (Peran A)

Terakhir diperbarui: 5 Desember 2026

## Konvensi umum

| Aspek         | Ketentuan                                                                                       |
| ------------- | ----------------------------------------------------------------------------------------------- |
| CRS           | WGS 84 / Kalimantan LAEA (114E, 0N), equal-area                                                 |
| Resolusi      | 30 m; luas 1 piksel = 0,09 ha                                                                   |
| Grid          | Semua raster identik dengan `reference_grid.tif` (5690 × 10118 piksel, origin −466530 / −35850) |
| Format raster | GeoTIFF, kompresi deflate, tile 256 × 256                                                       |
| Format CSV    | Pemisah kolom `;`, desimal titik `.` (baca dengan `pd.read_csv(f, sep=";")`)                    |
| Penamaan file | `wilayah_sumber_tahun_crs-resolusi_isi`                                                         |

## Raster

| File                                               | Tipe  | NoData | Nilai                                                                                                               |
| -------------------------------------------------- | ----- | ------ | ------------------------------------------------------------------------------------------------------------------- |
| `reference_grid.tif`                               | uint8 | —      | 1 = dalam wilayah studi; 0 = luar                                                                                   |
| `target_oil_palm.tif`                              | uint8 | 255    | 1 = sawit (MapBiomas C5 2025, kode 35); 0 = non-sawit valid; 255 = invalid (luar wilayah, NoData, perairan kode 33) |
| `valid_data_mask.tif`                              | uint8 | —      | 1 = valid untuk sampling/inference; 0 = tidak valid (v1: belum termasuk NoData raster X)                            |
| `spatial_split.tif`                                | uint8 | —      | 0 = tidak dipakai/di luar mask; 1 = train; 2 = val; 3 = test; 9 = buffer (bukan pusat patch)                        |
| `ketapang_c5_2025_laea30m_landcover.tif` (interim) | int16 | −9999  | Kode kelas MapBiomas (lihat legenda sumber)                                                                         |

## Vektor

| File                           | Field penting                                                                   | Keterangan                                               |
| ------------------------------ | ------------------------------------------------------------------------------- | -------------------------------------------------------- |
| `ketapang_boundary_laea.gpkg`  | `district_id`, `district_name`                                                  | Batas kabupaten, 1 fitur                                 |
| `ketapang_kecamatan_laea.gpkg` | `KDCPUM` (kunci), `WADMKC`, `KDCBPS`, `LUASWH`                                  | 20 kecamatan; `LUASWH` bernilai km² meskipun berlabel HA |
| `spatial_blocks.gpkg`          | `block_id`, `valid_px`, `sawit_px`, `sawit_frac`, `strata`, `eligible`, `split` | 576 blok 9,6 km                                          |

## Tabel (`outputs/tables/`)

| File                                    | Isi                                                       |
| --------------------------------------- | --------------------------------------------------------- |
| `ketapang_c5_2025_distribusi_kelas.csv` | Piksel, luas, dan persentase per kelas tutupan lahan 2025 |
| `ketapang_target_y_qa.csv`              | Distribusi nilai Y                                        |
| `ketapang_valid_mask_qa.csv`            | Piksel valid per komponen mask                            |
| `ketapang_split_qa.csv`                 | Piksel valid dan sawit per split                          |
