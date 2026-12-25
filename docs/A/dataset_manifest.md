# Dataset Manifest — RAW SIPL (Peran A)

Tanggal: 2026-12-06
Wilayah: Kabupaten Ketapang (BIG 61.04)
CRS: WGS 84 / Kalimantan LAEA (114E, 0N); resolusi 30 m; 5690 × 10118 piksel
Status validasi silang: LOLOS SEMUA

## File

| File | Tipe | NoData | MB | SHA-256 (16) | Keterangan |
|---|---|---|---|---|---|
| `data/03_processed/reference_grid/reference_grid.tif` | uint8 | None | 0.15 | `4f15862a715f764f` | 1=dalam wilayah studi, 0=luar. Acuan grid untuk semua raster X dan Y |
| `data/03_processed/target/target_oil_palm.tif` | uint8 | 255.0 | 0.69 | `829164a8c59dd02e` | 1=sawit (MapBiomas C5 2025 kode 35), 0=non-sawit, 255=invalid (luar wilayah, NoData, perairan) |
| `data/03_processed/mask/valid_data_mask.tif` | uint8 | None | 0.24 | `3c16713cbcfc5353` | 1=valid untuk sampling/inference, 0=tidak. Versi v1 (belum termasuk NoData raster X dari B) |
| `data/03_processed/splits/spatial_split.tif` | uint8 | None | 0.28 | `7685987cbb635d97` | 0=tidak dipakai, 1=train, 2=val, 3=test, 9=buffer. Blok 320 px, buffer 16 px, seed 42 |
| `data/03_processed/reference_grid/grid_specification.json` | — | — | 0.0 | `5887c13033ad1f02` | Spesifikasi grid (CRS, transform, konvensi untuk B dan C) |
| `data/03_processed/reference_grid/ketapang_boundary_laea.gpkg` | — | — | 1.89 | `d79c6e606d5bec9a` | Batas Kab. Ketapang (BIG 2026, kode 61.04) dalam LAEA |
| `data/03_processed/reference_grid/ketapang_kecamatan_laea.gpkg` | — | — | 4.42 | `f01d855c166fc81d` | 20 kecamatan Ketapang (BIG Juni 2026, kunci KDCPUM) dalam LAEA |
| `data/03_processed/splits/spatial_blocks.gpkg` | — | — | 0.25 | `488447466c3c3494` | 576 blok 9,6 km dengan atribut statistik, strata, dan split |

## Ringkasan label dan split

| Split | Piksel valid | Piksel sawit | % sawit |
|---|---|---|---|
| train | 21,602,978 | 4,521,304 | 20.93 |
| val | 4,269,311 | 901,361 | 21.11 |
| test | 4,190,719 | 878,327 | 20.96 |
| buffer | 2,810,519 | 611,876 | 21.77 |

## Catatan untuk C

- Pusat patch hanya boleh di piksel dengan `spatial_split` ∈ {1, 2, 3} sesuai split-nya; nilai 9 (buffer) dan 0 tidak boleh menjadi pusat patch.
- Buffer 16 px aman untuk patch ≤ 32 px. Patch lebih besar → bentuk ulang split dengan BUFFER_PX = ½ ukuran patch.
- Normalisasi raster X memakai statistik piksel train saja.
- `valid_data_mask` v1 akan diperbarui menjadi v2 setelah raster X dari B tersedia.

## Sumber proses

Notebook: `02_data_audit` → `03_reference_grid` → `04_target_preparation` → `05_valid_data_mask` → `06_spatial_splitting` → `07_dataset_validation`
