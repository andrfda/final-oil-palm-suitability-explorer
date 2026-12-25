# Decision Log — RAW SIPL (Peran A)

Format: ID · tanggal · keputusan · alasan · alternatif · status

---

## D-001 · 2026-12-05 · Wilayah studi: Kabupaten Ketapang (Kalimantan Barat)

**Keputusan.** Wilayah studi diubah dari rencana awal "satu kabupaten di Kalimantan Timur" menjadi Kabupaten Ketapang. Batasan Kaltim merupakan keputusan internal, bukan arahan dosen.

**Alasan.**

- Indeks urgensi ekspansi sawit tertinggi di antara 47 kabupaten Kalimantan (0,95; MapBiomas C5 2010–2025), dan peringkat ini tetap stabil pada uji sensitivitas bobot (peringkat 1 pada 4 dari 5 skenario).
- Hutan rawa gambut seluas ±237.765 ha (2025) dan konversi hutan rawa gambut menjadi sawit ±41.956 ha (2010–2025), sehingga analisis overlay gambut (RQ4) memiliki substansi.
- Bounding box raster 57,6 juta piksel, lebih ringan daripada Kutai Timur (76,2 juta piksel).
- Kelayakan untuk CNN setara dengan Kutai Timur: rasio sawit:non-sawit 1:3,8; stabilitas label 2020→2025 sebesar 99,6%; 53% blok 10 km memiliki sawit ≥5%.

**Alternatif yang dipertimbangkan.** Kutai Timur (cadangan utama), Kutai Barat, Berau, Paser, PPU.

**Risiko dan syarat.**

- Ketersediaan data variabel X (jalan, permukiman, tanah) untuk Ketapang perlu dicek oleh B.
- Topografi relatif homogen, sehingga elevasi dan lereng berpotensi kurang diskriminatif.
- Kelas tanaman tahunan (±571.191 ha) berpotensi menjadi pengecoh.

**Tindak lanjut.** D menginformasikan perubahan wilayah kepada dosen (tahap 1.4); dokumen rencana bagian 1 dan 10 direvisi.

**Status.** Final (internal).

---

## D-002 · 2026-12-05 · Data target: MapBiomas "Koleksi 5" tahun 2025

**Keputusan.** Label Y dibentuk dari raster 2025 versi LAEA 30 m (`mapbiomas_c5_2025_LAEA_30m.tif`).

**Alasan.** Tahun terbaru yang tersedia; grid identik dengan seri 1990–2024 dan sudah tervalidasi (CRS, ukuran, posisi piksel, pola NoData).

**Catatan.** Angka C5 tidak dibandingkan langsung dengan angka FF yang memakai Collection 4, karena legenda C5 memisahkan kelas baru (karet, kebun kayu, tanaman tahunan). ID asset GEE untuk "Koleksi 5" belum terverifikasi.

**Status.** Final.

---

## D-003 · 2026-12-05 · Kode kelas sawit = 35

**Dasar.** `Legenda_tutupan_lahan.csv` pada dokumentasi data sumber.

**Status.** Terverifikasi.

---

## D-004 · 2026-12-05 · Reference grid: crop dari grid LAEA 30 m Kalimantan

**Usulan.** Reference grid memakai window grid induk (col 4483, row 17459, 5690 × 10118 piksel) dalam CRS Kalimantan LAEA, bukan UTM.

**Alasan.** Proyeksi equal-area sehingga luas = jumlah piksel × 0,09 ha; label Y tidak perlu di-resample; origin window tepat berada pada kelipatan 30 m grid induk.

**Status.** Usulan — menunggu persetujuan C (spesifikasi CNN) dan B (raster X).

---

## D-005 · 2026-12-05 · Struktur folder proyek

**Keputusan.** Data dipisahkan berdasarkan tahap pengolahan (`01_raw` → `02_interim` → `03_processed` → `04_received`). Data MapBiomas berukuran besar dirujuk dari Google Drive melalui `config/project.yaml`, tidak disalin.

**Catatan.** `ketapang_big2026_kabupaten_4326.gpkg` (semula `Kabupaten_Ketapang.gpkg`, diganti nama sesuai konvensi `wilayah_sumber_level_crs`) adalah hasil filter BIG 2026 (kode 61.04) dan disimpan di `01_raw/boundaries`. Geometrinya identik dengan sumber (selisih 0 km²); kolom METADATA tidak ikut disimpan, sehingga versi sumber dicatat di sini.

**Status.** Final.

## D-006 · 2026-12-05 · Reference grid v1 dibentuk

**Keputusan.** `reference_grid.tif` (uint8; 1 = dalam wilayah studi, 0 = luar) dan `grid_specification.json` dibentuk dari window grid induk sesuai D-004: 5690 × 10118 piksel, origin (−466530, −35850) m, resolusi 30 m. Piksel dalam wilayah ditentukan dengan aturan pusat piksel (`all_touched=False`), konsisten dengan proses crop.

**Verifikasi.** Jumlah piksel dalam wilayah = 33.459.760, sama dengan hasil crop; tidak ada piksel valid tutupan lahan di luar grid. Luas raster 3.011.378,40 ha, sedangkan luas vektor 3.011.367,42 ha (selisih 10,98 ha atau 0,0004% akibat efek tepi piksel). Statistik penelitian menggunakan luas raster.

**Status.** v1 — usulan, menunggu persetujuan B dan C.

---

## D-007 · 2026-12-05 · Spatial split terstratifikasi

**Keputusan.** Wilayah dibagi menjadi blok 320 × 320 piksel (9,6 km). Blok dengan piksel valid ≥ 25% dialokasikan ke train/val/test dengan rasio 70:15:15 per strata proporsi sawit (< 1%, 1–10%, 10–30%, ≥ 30%), seed 42. Buffer 16 piksel diterapkan pada tepi blok yang bertetangga dengan split berbeda, dan piksel buffer tidak boleh menjadi pusat patch.

**Hasil.** 576 blok (352 layak; 246 train, 53 val, 53 test). Setelah buffer, proporsi piksel adalah 71,9 : 14,2 : 13,9 dengan proporsi sawit 20,9–21,1% pada setiap split. Sebanyak 332.578 piksel valid pada blok yang tidak layak hanya digunakan untuk inference.

**Alasan.** Sebaran sawit menggerombol di bagian tengah–selatan, sehingga alokasi acak berisiko menghasilkan test set yang tidak representatif.

**Status.** Usulan — buffer 16 piksel hanya aman untuk patch ≤ 32 piksel; menunggu konfirmasi ukuran patch dari C.

---

## D-008 · 2026-12-05 · Batas kecamatan: BIG edisi Juni 2026

**Keputusan.** Batas kecamatan diambil dari layanan ArcGIS REST BIG `BATAS_KECAMATAN_AR` (query `KDPKAB='61.04'`), edisi yang sama dengan batas kabupaten.

**Verifikasi.** 20 kecamatan (sesuai jumlah kecamatan Ketapang setelah pemekaran Kayong Utara tahun 2007); gabungan kecamatan identik dengan batas kabupaten (selisih 0 km²); tidak ada tumpang tindih. Nomor KDCPUM yang tidak berurutan merupakan kecamatan yang kini berada di Kabupaten Kayong Utara.

**Catatan.** Field `LUASWH` berlabel "(HA)" tetapi nilainya dalam km² (total 30.113,7 = 3.011.367 ha) dan sama dengan luas geometri. Field ini tidak digunakan untuk statistik; luas dihitung dari raster.

**Status.** Final.

---

## Pending

| ID    | Isu                                          | Pihak   | Target  | Status                                        |
| ----- | -------------------------------------------- | ------- | ------- | --------------------------------------------- |
| P-001 | Apakah perairan (kode 33) dimasukkan ke mask | A, B, C | 6 Des   | Ditutup 5 Des — perairan → 255 (dasar A.3.11) |
| P-002 | Ukuran blok spasial dan aturan buffer patch  | A, C    | 6 Des   | Usulan D-007; menunggu C                      |
| P-003 | Sumber batas kecamatan Ketapang              | A       | 6 Des   | Ditutup 5 Des — D-008                         |
| P-004 | Ketersediaan data X untuk Ketapang           | B       | 5–6 Des | Terbuka                                       |
| P-005 | Mask v2 (gabung NoData raster X)             | A, B    | 8 Des   | Menunggu raster X dari B                      |
