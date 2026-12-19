# Sumber Data Laporan Marketing-Sales

## 1. Cakupan dan status verifikasi

- Tanggal pemeriksaan: **14 Desember 2026 (Asia/Jakarta/WIB)**.
- Sumber akses: MCP **silmi-sheet-marketing-sales**.
- Ditemukan **1 workbook unik** melalui pencarian `sales` dan `laporan`; keduanya mengembalikan workbook yang sama. Pencarian `silmi` kosong. Pada pemeriksaan sebelumnya, pencarian `marketing-sales` dan `marketing` juga kosong.
- Dokumentasi ini mencakup **seluruh 42 tab workbook yang ditemukan**, termasuk salinan, input, data mentah, tampilan laporan, dan tab hitung: Selvi 13, Emil 9, Nikmah 20.
- Identitas tab dikonfirmasi ulang melalui pencarian MCP. Metadata struktur berasal dari pembacaan metadata workbook pada sesi yang sama. Header/sampel telah dibaca pada **seluruh 42 tab**: 25 tab awal dan 17 tab tambahan saat melengkapi format laporan. Ini pemeriksaan struktur/sampel, bukan audit seluruh baris, formula, hubungan antartab, Apps Script, atau jadwal pembaruan.
- Keterbatasan penemuan: tool tersedia mencari workbook berdasarkan nama/URL, bukan menampilkan inventaris seluruh Google Drive. Dokumen ini mencakup semua sumber yang berhasil ditemukan melalui konektor pada pencarian tersebut, **bukan jaminan seluruh spreadsheet organisasi**.
- **Peringatan kualitas data:** workbook berjudul TEST dan banyak sampel berlabel DUMMY/SINTETIS Januari 2027. Sampel tersebut bukan transaksi nyata. Baris yang tidak berlabel dummy pun belum otomatis terverifikasi sebagai data produksi.

## 2. Identitas workbook

| Properti | Nilai |
|---|---|
| Nama persis | TEST LAPORAN SALES |
| Spreadsheet ID | `1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q` |
| URL | https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit |
| Zona waktu metadata | Asia/Jakarta |
| Locale metadata | en_US |
| Waktu modifikasi yang dilaporkan MCP | `2026-12-14T02:50:38.417Z` |
| Jumlah tab | 42 |
| Status sumber produksi | BELUM ADA DATA — Lukman/pemilik workbook perlu mengonfirmasi workbook produksi yang benar. |
| Pemilik file dan otoritas persetujuan | BELUM ADA DATA — perlu konfirmasi pemilik workbook. |
| Jadwal pembaruan/SLA | BELUM ADA DATA — perlu konfirmasi pengelola setiap kelompok laporan. |

Nama Selvi, Emil, dan Nikmah di bawah adalah **kelompok berdasarkan judul tab**, bukan verifikasi jabatan, kepemilikan file, atau penanggung jawab resmi. Penetapan PIC resmi perlu dikonfirmasi kepada Lukman/pemilik workbook.

## 3. Inventaris lengkap tab

**Legenda status:**
- **H**: identitas, header, dan sampel baris awal telah diperiksa; bukan audit semua isi/formula.
- **M**: identitas dan metadata tersedia; header/isi belum diperiksa. Fungsi yang ditulis untuk M adalah **(asumsi berdasarkan nama tab)**.

Judul di dalam backtick dipertahankan persis, termasuk spasi ganda, `Copy of`, `-`, dan `--`. `gid` adalah pengenal tab, bukan spreadsheet ID. Tautan pada gid membuka tab terkait.

### 3.1 Kelompok Selvi — 13 tab

| No. | Judul tab persis | gid / tautan tab | Fungsi/cakupan | Status |
|---|---|---|---|---|
| 1 | `(LAPORAN SELVI) - OMSET` | [0](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=0) | Target, pencapaian, ecer, selisih, GP per channel; blok target terpisah di kanan. | H |
| 2 | `Copy of (LAPORAN SELVI) - OMSET` | [841156468](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=841156468) | Input mingguan 6 channel, target dan rekap; DUMMY Januari 2027, bukan identik tab asli November. | H |
| 3 | `(LAPORAN SELVI) - PROGRAM` | [27687287](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=27687287) | Target minimal/maksimal, pencapaian, status dan kendala program. | H |
| 4 | `Copy of (LAPORAN SELVI) - PROGRAM` | [1887877984](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1887877984) | Input mingguan 6 program, target dan rekap; DUMMY Januari 2027. | H |
| 5 | `(LAPORAN SELVI) - PENJUALAN MODEL BARU` | [1117783370](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1117783370) | Penjualan produk melalui mitra, online dan offline/toko. | H |
| 6 | `Copy of (LAPORAN SELVI) - PENJUALAN MODEL BARU` | [488578625](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=488578625) | Input mingguan 3 produk dan rekap; DUMMY Januari 2027. | H |
| 7 | `(LAPORAN SELVI) - TK SILMI GALLERY CANVASING` | [1812358078](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1812358078) | Tahapan canvasing/deal seragam; input dan tampilan berdampingan. | H |
| 8 | `(LAPORAN SELVI) - TK SILMI GALLERY KONSINYASI` | [1050651405](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1050651405) | Customer, jumlah pcs dan nominal konsinyasi. | H |
| 9 | `(LAPORAN SELVI) - TOKO BREAKDOWN TARGET` | [190762219](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=190762219) | Breakdown target toko; hubungan dengan keluarga tab Input/Raw/Laporan belum diaudit. | H |
| 10 | `Input Target - (LAPORAN SELVI) -- TOKO BREAKDOWN TARGET` | [1846488191](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1846488191) | Input periode, hierarki target dan realisasi pekan ini; kolom otomatis di kanan. | H |
| 11 | `Laporan Target - (LAPORAN SELVI) -- TOKO BREAKDOWN TARGET` | [1057549566](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1057549566) | Tampilan target dan realisasi total berdasarkan rentang tanggal/periode. | H |
| 12 | `Data Raw - (LAPORAN SELVI) -- TOKO BREAKDOWN TARGET` | [647922216](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=647922216) | Catatan target dan realisasi per tanggal input. | H |
| 13 | `Hitung - (LAPORAN SELVI) -- TOKO BREAKDOWN TARGET` | [1264049692](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1264049692) | Tab bantu perhitungan; formula dan dependensi belum diperiksa. | H |

### 3.2 Kelompok Emil — 9 tab

| No. | Judul tab persis | gid / tautan tab | Fungsi/cakupan | Status |
|---|---|---|---|---|
| 14 | `(LAPORAN EMIL) - BREAKDOWN TARGET COPY` | [384644731](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=384644731) | Salinan breakdown target; keaktifan belum diketahui. | H |
| 15 | `(LAPORAN EMIL) - POIN BOOSTER` | [2141105441](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=2141105441) | Poin booster, varian satu spasi sebelum tanda hubung. | H |
| 16 | `Input Target - (LAPORAN EMIL) - BREAKDOWN TARGET` | [1828223244](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1828223244) | Input target bertingkat dan realisasi pekan ini. | H |
| 17 | `Laporan Target - (LAPORAN EMIL) - BREAKDOWN TARGET` | [300834592](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=300834592) | Tampilan target dan realisasi total berdasarkan periode/tanggal. | H |
| 18 | `Data Raw - (LAPORAN EMIL) - BREAKDOWN TARGET` | [1426427025](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1426427025) | Catatan target dan realisasi per tanggal input. | H |
| 19 | `(LAPORAN EMIL)  - POIN BOOSTER` | [861500012](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=861500012) | Input poin per program/customer/model, master referensi dan rekap; dua spasi sebelum tanda hubung. | H |
| 20 | `(LAPORAN EMIL) - POIN BULANAN` | [440312520](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=440312520) | Poin bulanan, varian satu spasi sebelum tanda hubung. | H |
| 21 | `(LAPORAN EMIL)  - POIN BULANAN` | [1431987840](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1431987840) | Input poin per kategori pembelian, master dan rekap; dua spasi sebelum tanda hubung. | H |
| 22 | `Hitung - (LAPORAN EMIL) - BREAKDOWN TARGET` | [199422295](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=199422295) | Tab bantu perhitungan; formula dan dependensi belum diperiksa. | H |

### 3.3 Kelompok Nikmah — 20 tab

| No. | Judul tab persis | gid / tautan tab | Fungsi/cakupan | Status |
|---|---|---|---|---|
| 23 | `(LAPORAN NIKMAH) - RINCIAN HASIL PER AKUN` | [465483729](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=465483729) | Target, omzet bersih, biaya, ROAS, rasio dan pembanding per akun. | H |
| 24 | `Copy of (LAPORAN NIKMAH) - RINCIAN HASIL PER AKUN` | [16192075](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=16192075) | Salinan rincian akun; kesamaan isi dan keaktifan belum diketahui. | H |
| 25 | `(LAPORAN NIKMAH) - PERFORMA TOKO` | [1645327772](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1645327772) | Performa toko; metrik belum diperiksa. | H |
| 26 | `(LAPORAN NIKMAH) - LEADS LANDING PAGE` | [579606125](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=579606125) | Jumlah leads, catatan chat terakhir dan closing per periode. | H |
| 27 | `(LAPORAN NIKMAH) - ANALISA PRODUK PER TOKO` | [870631327](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=870631327) | Analisis produk per toko; metrik belum diperiksa. | H |
| 28 | `(LAPORAN NIKMAH) - RINGKASAN HASIL LIVE` | [104697132](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=104697132) | Ringkasan live; metrik/dependensi belum diperiksa. | H |
| 29 | `(LAPORAN NIKMAH) - RINCIAN LIVE` | [1427791897](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1427791897) | Rincian live; metrik belum diperiksa. | H |
| 30 | `(LAPORAN NIKMAH) - RINGKASAN PERFORMA TOKO SHOPEE` | [931846803](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=931846803) | Ringkasan Shopee; metrik/dependensi belum diperiksa. | H |
| 31 | `(LAPORAN NIKMAH) - RINCIAN PER TOKO SHOPEE` | [1103548115](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1103548115) | Rincian Shopee; varian satu tanda hubung. | H |
| 32 | `(LAPORAN NIKMAH) -- RINCIAN PER TOKO SHOPEE` | [305136770](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=305136770) | Rincian Shopee; varian dua tanda hubung, tidak diasumsikan identik. | H |
| 33 | `(LAPORAN NIKMAH) -- ANALISA PRODUK PER TOKO` | [1371747465](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1371747465) | Analisis produk per toko; varian dua tanda hubung. | H |
| 34 | `(LAPORAN NIKMAH) - RINGKASAN PERFORMA TOKO TIK TOK` | [497408270](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=497408270) | Ringkasan TikTok; metrik/dependensi belum diperiksa. | H |
| 35 | `(LAPORAN NIKMAH) - DATA AFFILIATE` | [1552741197](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1552741197) | Data affiliate; metrik belum diperiksa. | H |
| 36 | `(LAPORAN NIKMAH) penjualan_produk` | [873952326](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=873952326) | Penjualan/pembatalan produk per tanggal, platform dan toko. | H |
| 37 | `(LAPORAN NIKMAH) shopee_harian` | [1842247725](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1842247725) | Pesanan, pengunjung dan konversi per toko; sampel sebenarnya agregat mingguan. | H |
| 38 | `(LAPORAN NIKMAH) live_harian` | [517239789](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=517239789) | Durasi, penonton, transaksi, biaya, omzet dan rasio live; sampel agregat mingguan. | H |
| 39 | `(LAPORAN NIKMAH) tiktok_harian` | [1824464287](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1824464287) | Impresi, pengunjung, klik dan konversi TikTok; sampel agregat mingguan. | H |
| 40 | `(LAPORAN NIKMAH) tiktok_video` | [1330896963](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1330896963) | Sampel video, waktu posting, tayangan, engagement dan CTR. | H |
| 41 | `(LAPORAN NIKMAH) shopee_rekap` | [1009950355](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=1009950355) | Rekap kategori metrik, nilai dan satuan per periode/toko. | H |
| 42 | `(LAPORAN NIKMAH) analisa` | [352619569](https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit#gid=352619569) | Analisis per periode, kategori, minggu dan kanal; nilai, satuan, status target dan catatan. | H |

## 4. Struktur kolom yang sudah terverifikasi melalui sampel

### 4.1 Selvi: omzet, program dan kegiatan toko

| gid | Letak header | Struktur teramati |
|---|---|---|
| 0 | A2:J2 | tanggal; channel; target; pencapaian; target ecer; pencapaian ecer; selisih; selisih ecer; TARGET GP; PENCAPAIAN GP. |
| 0 | L2:Q2 | Blok TARGET OMSET: Periode Mulai; Periode Akhir; Channel; Target; Target Ecer; Target GP. Jangan menjumlah input target dan tampilan pencapaian sebagai transaksi berbeda. |
| 27687287 | A2:K2 | Tanggal; Nama Program; Jenis Target; Target Minimal; Target Maksimal; Pencapaian; Selisih Minimal; Selisih Maksimal; Jenis Program; Status; Kendala. |
| 1117783370 | A2:J2 | Tanggal; PRODUK; MITRA (PCS); MITRA KEEP; MITRA KIRIM; ONLINE (PCS); ONLINE (OMSET); OFFLINE / TOKO (PCS); OFFLINE / TOKO (OMSET); TOTAL OMSET. Satuan MITRA KEEP/KIRIM belum dikonfirmasi. |
| 1812358078 | A3:D3 dan H3:K3 | Tanggal; Tahapan; Keterangan; Hasil Tahapan. Dua blok menampilkan input/tampilan kegiatan; sampel berlabel sintetis. |
| 1050651405 | A2:D2 | TANGGAL; Customer; Jumlah (PCS); Nominal (Rp). Sampel sintetis. |

Arah selisih pada sampel OMSET dan PROGRAM berbeda; periksa formula sebelum menghitung ulang. Tanggal sampel OMSET/PROGRAM/model baru tidak otomatis periode yang sama dengan sampel dummy Januari 2027.

### 4.2 Target bertingkat Selvi dan Emil

Struktur berikut dibaca terpisah pada kedua kelompok, bukan diasumsikan dari nama saja.

| Kelompok | Input Target gid | Laporan Target gid | Data Raw gid |
|---|---|---|---|
| Selvi | 1846488191 | 1057549566 | 647922216 |
| Emil | 1828223244 | 300834592 | 1426427025 |

**Input Target** — header baris 5; data mulai baris 6:
- A: Periode.
- B:K: Level 1–Level 10.
- L: Target.
- M: Realisasi pekan ini.
- N: Tanggal input.
- O: Keterangan.
- P:U: Target ID; Nama target lengkap; Validasi; Periode efektif; Kedalaman; Tanggal efektif. Kolom ini ditandai otomatis dalam petunjuk workbook.
- B3: Tanggal default.

**Laporan Target** — header baris 5; data mulai baris 6:
- A:J: Level 1–Level 10.
- K: Target.
- L: Realisasi total.
- M: Keterangan.
- B3: Mulai; E3: Sampai; H3: Periode.

**Data Raw** — header baris 1; A:G:
`target_id`, `tanggal_input`, `nama_target`, `realisasi`, `keterangan`, `periode`, `target`.

Petunjuk tampilan menyatakan realisasi langsung mengalahkan jumlah anak dan angka nol adalah realisasi sah. Itu belum merupakan audit implementasi formula/Apps Script. Sampel raw berisi delta mingguan dan target yang berulang per tanggal. Jangan menjumlah target berulang, mencampur delta dengan kumulatif, atau menambahkan induk dan anak sekaligus.

Tab Hitung baru terinventarisasi. Alur **Input Target → Data Raw → Hitung/Laporan Target** adalah **(asumsi berdasarkan nama dan petunjuk tampilan)**; dependensi sel dan proses penyimpanan perlu diperiksa sebelum otomatisasi tulis. Petunjuk menu TARGET > SAVE bukan API yang sudah terverifikasi.

### 4.3 Emil: poin

| gid | Bagian | Struktur teramati |
|---|---|---|
| 861500012 | A3:E3 input | Tanggal; Nama Program; Customer; Model Produk; Point. |
| 861500012 | H3:J3 master | Customer; Model Produk; Nama Program. |
| 861500012 | L3:R3 rekap | NAMA PROGRAM; CUSTOMER; kolom model produk; TOTAL. Pada sampel modelnya SYAQILA ABAYA, IZUMY ABAYA, MAIDA DRESS, IZZAH ABAYA. |
| 861500012 | Parameter periode | M1 mulai dan O1 akhir pada sampel. |
| 1431987840 | A3:E3 input | Tanggal; Nama Program; Customer; Kategori Pembelian; Point. |
| 1431987840 | H3:J3 master | Customer; Model Produk; Nama Program. Nama header master tetap Model Produk walau input memakai Kategori Pembelian. |
| 1431987840 | M3:S3 rekap | NAMA PROGRAM; CUSTOMER; OMSET; REPEAT ORDER; PENJUALAN BOOSTER; ORDER WEB; TOTAL. |
| 1431987840 | Parameter periode | N1 mulai dan P1 akhir pada sampel. |

Jangan menganggap varian satu spasi gid 2141105441/440312520 identik dengan varian dua spasi di atas. Aturan konversi transaksi menjadi poin, daftar model/kategori yang sah, dan status sumber produksi: **BELUM ADA DATA**, perlu konfirmasi pengelola laporan Emil.

### 4.4 Nikmah: performa akun dan leads

**gid 465483729**, header A1:S1:
TANGGAL AWAL; TANGGAL AKHIR; AKUN; TARGET; OMSET BERSIH; KURANG; BIAYA IKLAN; BIAYA IKLAN + PPN; KOIN & ADMIN; KOMISI AFFILIATE; TOTAL; OMSET SHOPEE VIDEO; ROAS; RASIO; RASIO MINGGU KEMARIN; ANALISIS; ROAS (1 BULAN TERAKHIR); ROAS MINGGU LALU; ANALISIS.

V1 memuat master AKUN TOKO. Header ANALISIS muncul dua kali, sehingga identifikasi harus memakai posisi kolom. Definisi ROAS dan RASIO serta basis biaya/PPN perlu diverifikasi; jangan diperlakukan sebagai metrik yang sama.

**gid 579606125**, header A2:E2:
PERIODE AWAL; PERIODE AKHIR; JUMLAH; CHAT TERAKHIR; CLOSING.

### 4.5 Nikmah: tab data terstruktur

Semua header di bawah berada di baris 1. Catatan dummy di kolom samping bukan kolom metrik.

| gid | Tab | Range header metrik | Kolom |
|---|---|---|---|
| 873952326 | penjualan_produk | A1:I1 | tanggal; platform; toko; produk; pembatalan_pcs; penjualan_iklan_langsung_pcs; penjualan_iklan_pcs; penjualan_ecoll_pcs; rasio_pembatalan. |
| 1842247725 | shopee_harian | A1:G1 | tanggal; minggu_ke; toko; jumlah_pesanan; total_pengunjung; konversi_omset_tercatat; pesanan_per_pengunjung. |
| 517239789 | live_harian | A1:P1 | tanggal; minggu_ke; durasi_jam; penonton; tambah_keranjang; penonton_bertahan; transaksi; biaya_iklan; biaya_koin; biaya_gaji; total_biaya; voucher_diklaim; omzet; view_per_jam; ra_bertahan; cr_conversion. |
| 1824464287 | tiktok_harian | A1:L1 | tanggal; minggu_ke; impresi_produk_total; pengunjung; transaksi; impresi_kartu_produk; impresi_affiliasi; impresi_video; klik_kartu_produk; klik_affiliasi; klik_video; cr_conversion. |
| 1330896963 | tiktok_video | A1:J1 | akun; url; produk; waktu_posting; tayangan_video; persentase_menonton; suka; dibagikan; ctr; interaksi. |
| 1009950355 | shopee_rekap | A1:K1 | periode_mulai; periode_akhir; kategori; toko; dari_toko; ke_toko; produk; detail; nilai; satuan; catatan. |
| 352619569 | analisa | A1:J1 | periode_mulai; periode_akhir; kategori; minggu_ke; kanal; detail; nilai; satuan; status_target; catatan. |

Sampel `shopee_harian`, `live_harian`, dan `tiktok_harian` adalah agregat mingguan, bukan observasi harian meskipun judulnya harian. Sampel `tiktok_video` berisi tautan dummy, bukan bukti video nyata. Pada sampel `penjualan_produk`, F/G/H ditandai sebagai tampilan metrik yang sama, bukan nilai untuk dijumlah lintas kolom. Pada sampel `shopee_harian`, F merupakan rasio pesanan/pengunjung, bukan omzet rupiah.

## 5. Cara akses dan pemeliharaan

1. Temukan workbook dengan `mcp__silmi_sheet_marketing_sales__spreadsheet_find`, parameter `spreadsheetRef` nama/URL; jangan menebak ID dari nama konektor.
2. Muat metadata melalui `mcp__silmi_sheet_marketing_sales__spreadsheet_metadata_get`, parameter `id` spreadsheet ID.
3. Baca sel melalui `mcp__silmi_sheet_marketing_sales__rows_get`, parameter `id`, `gid` string, `range` A1 dan `render` eksplisit:
   - `FORMATTED_VALUE`: tampilan sumber.
   - `UNFORMATTED_VALUE`: angka/nilai dasar; tanggal native dapat berupa serial.
   - `FORMULA`: pemeriksaan rumus, bukan jaminan audit Apps Script.
4. Panggil tool_describe bila schema belum diketahui. Runtime lokal dapat membatasi satu entri per tool_call; baca independen dapat dibungkus parallel wrapper.
5. Saat memperbarui katalog, gabungkan hasil pencarian berdasarkan spreadsheet ID, tab berdasarkan gid. Cocokkan judul persis, jumlah tab, status header dan tautan. Simpan catatan batas verifikasi, bukan klaim semua data sudah diaudit.
6. Perbarui file ini jika topiknya sama, bukan membuat katalog duplikat. Untuk workflow, gunakan skill `laporan-marketing`.

## 6. Aturan pemakaian dan risiko

- **Hanya baca** untuk tugas dokumentasi/analisis. Jangan SAVE, mengubah filter/parameter, menimpa formula, atau menulis ke Data Raw tanpa permintaan yang jelas.
- Jangan memperlakukan semua tab sebagai transaksi berbeda: salinan, input, raw, hitung dan laporan dapat menggambarkan data yang sama.
- Jangan menggabungkan omzet live, canvasing, konsinyasi dan penjualan produk ke omzet kanal tanpa memeriksa tumpang tindihnya.
- Kosong berbeda dari nol. Pertahankan nilai asli; `BELUM ADA DATA` bukan angka nol.
- Locale workbook en_US tidak menjamin seluruh sel bertipe/format seragam. Sampel memuat tanggal teks Indonesia/Inggris, dd/mm/yyyy, serial Sheets, pemisah ribuan koma, serta persentase yang tampil sebagai persen atau desimal. Periksa tipe/render sebelum konversi.
- Ukuran grid pada metadata adalah kapasitas, bukan jumlah baris transaksi. Ambil data bertahap sesuai cakupan, lalu hitung/deduplikasi dengan kode.
- Penetapan sumber utama, aturan alias channel/toko, kunci unik baris, definisi GP/ROAS/rasio, dan jadwal pembaruan belum dikonfirmasi. Jangan menyajikan interpretasi sementara sebagai SOP resmi.
- Jangan menyimpan dump pelanggan, nomor kontak, credentials, token, atau API key dalam dokumentasi ini.

## 7. Kekurangan data dan tindakan yang diperlukan

| Yang perlu dipastikan | Pihak untuk konfirmasi | Dampak jika belum tersedia |
|---|---|---|
| Daftar workbook laporan lain yang tidak ditemukan melalui nama pencarian dan aksesnya | Lukman/pemilik konektor | Kelengkapan seluruh organisasi belum dapat dijamin. |
| URL workbook produksi dan pemisahan data dummy/aktual | Lukman/pemilik workbook | Data TEST tidak layak dianggap laporan aktual. |
| PIC resmi, jadwal input, SLA, periode pelaporan dan tab aktif/salinan | Pengelola kelompok Selvi, Emil, Nikmah; dikonfirmasi pemilik workbook | Data bisa ganda, tertinggal atau salah periode. |
| Kelengkapan histori, definisi metrik dan formula semua tab | Pengelola masing-masing kelompok dan pemeriksaan lanjutan | Seluruh header/sampel telah diperiksa, tetapi isi lengkap/implementasi belum seluruhnya diaudit. |
| Formula, alur SAVE, dependensi Hitung/Laporan dan aturan agregasi | Pemilik workbook/pengelola otomatisasi | Otomatisasi tulis belum aman diterapkan. |
| Definisi metrik, satuan MITRA KEEP/KIRIM, alias channel dan basis biaya | Pengelola laporan terkait | Risiko salah perbandingan/penjumlahan. |

Tenggat konfirmasi: **BELUM ADA DATA — perlu disepakati dengan pihak terkait**. Tabel ini adalah daftar kebutuhan verifikasi, bukan penugasan atau tenggat yang sudah disetujui.

## 8. Bukti dan referensi lokal

- [Inventaris metadata workbook](laporan-marketing-struktur.json): spreadsheet ID, judul, locale, zona waktu, seluruh gid/judul tab, kapasitas grid dan merge.
- [Skill laporan-marketing](../skills/laporan-marketing/SKILL.md): prosedur pembacaan, verifikasi dan pelaporan.
- [Referensi struktur yang telah dibaca](../skills/laporan-marketing/references/struktur.md): 22 tab awal; tiga tab tambahan dipetakan di bawah dan dalam [referensi format manual](../skills/laporan-marketing/references/format-manual.md).
- Konfirmasi terbaru identitas workbook/tab: hasil MCP spreadsheet_find untuk `sales` dan `laporan` pada tanggal pemeriksaan; hasil identik dideduplikasi sebagai satu workbook.

Tidak ada perubahan pada Google Sheets selama penyusunan dokumentasi ini.

## 9. Tambahan terverifikasi: sumber format manual Selvi

Ketiga tab berikut dibaca penuh pada 14 Desember 2026 menggunakan UNFORMATTED_VALUE. Semuanya berlabel SINTETIS/DUMMY, input berakhir pada 7/14/21/28 Januari 2027. Header di baris 3, data mulai baris 4. Tab asli berperiode lain tidak dicampur ke seri ini.

| gid | Blok input | Target | Rekap | Cakupan input bertanggal |
|---|---|---|---|---|
| 841156468 | A:E: Tanggal, Channel, Pencapaian, Pencapaian Ecer, Pencapaian GP | G:L: Periode Mulai/Akhir, Channel, Target, Target Ecer, Target GP | N:V: channel, target/capaian, ecer, selisih, GP | 24 baris; 6 channel × 4 minggu |
| 1887877984 | A:D: Tanggal, Nama Program, Pencapaian, Kendala | F:L: periode, program, jenis target, target minimal/maksimal, jenis program | N:T: program, jenis target, target minimal/maksimal, jenis program, pencapaian, kendala | 24 baris; 6 program × 4 minggu |
| 488578625 | A:J: Tanggal, PRODUK, MITRA (PCS), MITRA KEEP, MITRA KIRIM, ONLINE (PCS), ONLINE (OMSET), OFFLINE / TOKO (PCS), OFFLINE / TOKO (OMSET), TOTAL OMSET | Tidak ada target terpisah dalam blok yang diperiksa | M:U: produk dan agregat metrik C:J | 12 baris; 3 produk × 4 minggu; baris formula tanpa tanggal tidak dihitung |

Jumlah input mingguan cocok dengan ringkasan pada ketiga tab. Ini rekonsiliasi fixture, bukan audit transaksi aktual. Kolom Kendala program berisi progres sintetis, bukan penyebab kendala. MITRA KEEP tidak menyatakan satuan; label pcs di format manual belum tervalidasi. “Online Toko (Rp)” pada format manual dipetakan secara terbuka ke OFFLINE / TOKO (OMSET), bukan dianggap metrik online tambahan. Konfirmasi kedua label ini dengan pengelola Selvi sebelum laporan aktual.

Catatan revisi format: label produk manual saat ini sudah menggunakan **Offline Toko (Rp)**. Catatan Online Toko di atas menjelaskan versi terdahulu, bukan instruksi mempertahankan label lama.

## 10. Header tambahan untuk format laporan lainnya

Pemeriksaan berikut menggunakan FORMATTED_VALUE pada rentang header dan sampel awal. Status H pada inventaris berarti struktur/sampel sudah dibaca; istilah metrik/dependensi belum diperiksa pada deskripsi lama berarti definisi, formula, atau histori lengkapnya belum diaudit. Format operasional lengkap berada di [format-laporan.md](format-laporan.md).

| gid | Rentang diperiksa | Struktur yang teramati |
|---|---|---|
| 1645327772 | A1:AD6 | Header baris 1: periode, toko, video, followers awal/akhir/selisih, etalase, iklan satuan/grup, penjualan iklan, biaya iklan, laba bersih, selisih pesanan iklan. Snapshot periode. |
| 870631327 | A1:Z5 | Header baris 3: produk, pembatalan pcs, iklan langsung pcs, iklan pcs, Ecoll pcs, persentase, analisa; blok toko terpisah. |
| 104697132 | A1:Z5 | Header baris 2: tanggal, durasi jam, view/jam, RA, CR, transaksi, analisis. Target tercetak di header perlu dikonfirmasi per periode. |
| 1427791897 | A1:Z5 | Header baris 2: tanggal, penonton, keranjang, bertahan, biaya iklan/koin/gaji/total, voucher, omzet. |
| 931846803 | A1:Z5 | Header baris 2: tanggal, konversi tiga toko, analisis; target tercetak pada nama kolom. |
| 1103548115 | A1:Z5 | Header dua tingkat: toko di baris 1; tanggal dan pesanan/pengunjung tiga toko di baris 2. |
| 305136770 | A1:Z6 | Parameter periode baris 1; toko baris 4; header tanggal, pesanan, pengunjung, konversi per toko baris 5. Nol ekspansi kalender dapat berarti tanpa observasi. |
| 1371747465 | A1:Z5 | Header produk/metrik baris 3; parameter platform, toko dan tanggal di kanan. Rekap dummy periode, bukan tambahan histori. |
| 497408270 | A1:Z5 | Header baris 2–3: tanggal, impresi, pengunjung, transaksi, CR, komponen impresi dan klik kartu/affiliate/video. |
| 1552741197 | A1:Z3 | Header baris 2: nama, link, produk, tanggal posting, tayangan, persentase menonton, suka, dibagikan, CTR, interaksi. |
| 190762219 | A1:AC6 | Header baris 2: periode, level 1–5, target, realisasi, keterangan, nama/induk/kedalaman, jenis, total, capaian, selisih, status, Cek, path dan ancestor. Sampel Cek memuat nama ganda/target kosong. |
| 1264049692 | A1:Z6 | Header baris 5: ID, Path, Level, Parent ID, Target terakhir, Realisasi langsung, Keterangan, Rollup level 10–1. |
| 384644731 | A1:AC5 | Header baris 1: level 1–5, target, realisasi, tanggal update, keterangan, helper hierarki/total/status/Cek/path. Snapshot lama. |
| 2141105441 | A1:Z5 | Matriks program/customer/model baris 1–2; label penilaian minimal 30 pcs. Tidak ada histori bertanggal pada header yang diperiksa. |
| 440312520 | A1:Z5 | Matriks program/customer/kategori poin baris 1–2: Omset, Repeat Order, Penjualan Booster, Order Web. Makna tanda '-' perlu konfirmasi. |
| 199422295 | A1:Z6 | Header baris 5 sama keluarga Hitung: ID/path/level/parent, target terakhir, realisasi langsung, keterangan, rollup level 10–1. |
| 16192075 | A1:AX5 | Input A:L header baris 4: tanggal, akun, target, omzet, iklan, iklan+PPN, koin/admin, komisi, total, omzet video, ROAS, RASIO. Master O, rekap R:AA, ekspansi rasio AD:AL. Target berulang dan nol kalender bukan basis penjumlahan/rata-rata otomatis. |
