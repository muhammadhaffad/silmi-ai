---
name: laporan-marketing
description: "Use when reporting marketing sales. Read Sheets safely."
version: 1.0.0
---

# Laporan Marketing-Sales Silmi

## Kapan digunakan
Gunakan untuk mempelajari struktur, membaca, memeriksa, dan menyusun laporan marketing-sales dari Google Sheets Silmi. Bahasa Indonesia; bedakan data sumber, perhitungan, dan asumsi. Jangan mengubah spreadsheet bila hanya diminta membaca atau menganalisis.

## Sumber dan batas verifikasi
- Workbook yang ditemukan melalui MCP: **TEST LAPORAN SALES**.
- Spreadsheet ID: `1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q`.
- URL: https://docs.google.com/spreadsheets/d/1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q/edit
- Metadata: locale `en_US`, zona waktu `Asia/Jakarta`; inventaris 42 tab.
- Pencarian `marketing-sales` dan `marketing` kosong; pencarian `sales` atau `laporan` menemukan workbook tersebut. Jangan menganggap nama konektor sebagai judul workbook.
- Struktur dipelajari dari metadata serta header/sampel seluruh 42 tab. Sebagian tab hanya diperiksa baris awal; ini bukan audit seluruh isi atau formula. Tidak seluruh data, formula, dan tab salinan telah diaudit. Workbook berjudul TEST dan banyak sampel berlabel DUMMY/SINTETIS Januari 2027; ini bukan bukti transaksi bisnis nyata atau workbook produksi.
- Inventaris lengkap lokal: `knowledge/laporan-marketing-struktur.json`, relatif terhadap workspace marketing-sales. Baca referensi `references/struktur.md` untuk kolom yang telah diperiksa.

## Tool
Gunakan MCP `silmi-sheet-marketing-sales`:
1. `mcp__silmi_sheet_marketing_sales__spreadsheet_find` dengan `spreadsheetRef` nama/URL untuk menemukan workbook dan daftar tab.
2. `mcp__silmi_sheet_marketing_sales__spreadsheet_metadata_get` dengan `id` untuk properti, ukuran grid, merge, dan inventaris.
3. `mcp__silmi_sheet_marketing_sales__rows_get` dengan `id`, `gid` string, `range` A1 dan `render` eksplisit. Gunakan `FORMATTED_VALUE` untuk membaca tampilan, `UNFORMATTED_VALUE` untuk angka/tanggal serial, `FORMULA` untuk memeriksa rumus.
Muat schema melalui tool_describe sebelum memanggil tool yang parameternya belum diketahui. Runtime lokal dapat menolak beberapa entri dalam satu tool_call; gunakan satu entri per pemanggilan dan parallel wrapper untuk baca independen. Jangan mengganti kegagalan tool dengan data rekaan.

## Prosedur
1. Baca ulang `knowledge/format-laporan.md` pada setiap permintaan laporan, termasuk “coba lagi”; file pengguna dapat berubah antarpermintaan. Ambil urutan bagian, kolom, satuan, aturan hierarki, dan cakupan dari versi terbaru, bukan dari PDF atau generator lama. Untuk permintaan lanjutan “buat laporan”, gunakan konteks format keluaran/periode yang sudah disepakati dan cakup seluruh kelompok dalam format terbaru kecuali pengguna membatasi. Jangan mengganti periode tanpa persetujuan atau menganggap izin memakai dummy sebagai permintaan data aktual.
2. Muat metadata terbaru. Cocokkan gid dengan judul persis; spasi ganda, `-`, `--`, dan `Copy of` membedakan tab. Jangan otomatis menggabungkan salinan.
3. Baca header dan beberapa baris awal pada tab relevan. Jangan mengasumsikan header selalu baris 1: judul, parameter, master referensi, input, dan output bisa berdampingan dalam satu tab.
4. Tandai data DUMMY/SINTETIS sebagai simulasi dan pisahkan dari data yang belum terverifikasi. Jangan menyimpulkan data non-dummy pasti transaksi nyata. Untuk laporan aktual, minta pemilik data mengonfirmasi sumber produksi.
5. Ambil semua baris dalam cakupan laporan secara bertahap. Simpan batch ke file workspace; deduplikasi, hitung cakupan, filter periode, dan agregasi memakai kode, bukan hitungan mental. Ukuran grid bukan jumlah baris berisi data.
6. Pertahankan kosong sebagai tidak tersedia dan nol sebagai nilai sah. Tangani tanggal teks Indonesia/Inggris, dd/mm/yyyy, dan serial Sheets secara eksplisit. Konfirmasi render/tipe sebelum konversi. Persentase bisa tampil sebagai `10.00%` maupun `0.2`; jangan mengubah pemisah angka secara membabi buta.
7. Cocokkan granularitas: tab bernama harian ternyata dapat berisi agregat mingguan. Jangan menjumlah ulang snapshot kumulatif, target berulang, input dengan output, atau induk dengan anak.
8. Verifikasi definisi metrik dan formula sebelum menghitung. Periksa selisih OMSET dan PROGRAM secara terpisah: arah selisih pada sampel berbeda. Jangan menganggap ROAS/RASIO sama atau mengarang basis GP/PPN/komisi.
9. Hasilkan artefak sesuai format keluaran yang diminta/disepakati; dalam rangkaian laporan PDF, permintaan lanjutan “buat laporan” tetap menghasilkan PDF, bukan hanya Markdown atau ringkasan chat. Simpan di `reports/` dengan nama yang membedakan revisi. Cantumkan workbook, gid/range, periode, waktu pembacaan WIB, status simulasi/aktual, cakupan dan batas kelengkapan. Bedakan waktu pengambilan sumber dengan waktu pembuatan PDF; jangan mengubah waktu lama menjadi klaim pembacaan baru.
10. Jika data kurang, tulis `BELUM ADA DATA` dan pihak yang perlu mengisi/konfirmasi berdasarkan kelompok nama tab: Selvi, Emil, atau Nikmah; peran ini indikasi nama tab, bukan verifikasi jabatan. Setiap usulan tindak lanjut berisi apa, siapa, dan tenggat; tenggat yang belum disetujui ditandai usulan.

## Gerbang format dan kelengkapan

- Sebelum membangun, buat daftar semua heading operasional pada format terbaru dan petakan tiap heading ke sumber, tabel, grafik bila diminta, analisis, serta status data. Bagian baru seperti konsinyasi tidak boleh hilang hanya karena generator lama belum memilikinya.
- Tampilkan tabel sebelum grafik/analisis yang berkaitan, dengan rentang tanggal minggu, satuan, total yang tepat dan sumber di dekatnya. Pertahankan matriks produk Selvi tiga kelompok nominal: Mitra Kirim, Online Omset, Offline Toko; jangan mengembalikan kolom yang dihapus pengguna.
- Format hierarki target: level 1 tanpa awalan; level 2 `-- `; level 3 `---- `; ulangi `--` sebanyak kedalaman−1. Uji helper label pada beberapa level sebelum merender karena generator lama dapat membawa aturan berbeda.
- Cocokkan manifest bagian dengan isi PDF masing-masing kelompok sebelum menambahkan sampul/daftar isi; judul yang hanya muncul di sampul tidak membuktikan bagian laporan tersedia.
- Nyatakan selesai hanya setelah seluruh bagian yang diminta hadir dalam artefak akhir dan telah diverifikasi. PDF parsial atau hasil subagent adalah komponen, bukan laporan lengkap. Jika proses paralel belum selesai, sampaikan status parsial tanpa mengklaim final.
- Gunakan `references/format-manual.md` untuk resep pembacaan format, penyusunan per kelompok, dan pemeriksaan PDF lengkap.

## Aturan target bertingkat
- Input Target: header baris 5, data mulai baris 6; A periode, B:K level 1–10, L target, M realisasi pekan ini, N tanggal input, O keterangan, P:U kolom otomatis. B3 tanggal default.
- Laporan Target: parameter B3 mulai, E3 sampai, H3 periode; header baris 5; A:J level, K target, L realisasi total, M keterangan.
- Data Raw: header baris 1, A:G `target_id`, `tanggal_input`, `nama_target`, `realisasi`, `keterangan`, `periode`, `target`.
- Petunjuk pada sumber menyatakan realisasi langsung mengalahkan jumlah anak dan nol sah. Ini dokumentasi tampilan, bukan audit kode implementasi. Periksa formula/rekonsiliasi sebelum mengandalkannya untuk laporan finansial.
- Jangan menambahkan realisasi induk dan anak sekaligus; jangan menjumlah target yang berulang tiap tanggal. Bedakan delta mingguan dari kumulatif.
- Menu TARGET > SAVE adalah petunjuk workbook, bukan API yang telah diverifikasi. Jangan menjalankannya dalam tugas baca, menulis ulang raw, atau menimpa formula P:U.

## Jebakan khusus
- Canvasing, konsinyasi, live, produk, dan rekap bisa memuat aktivitas/omzet yang sudah tercakup kanal lain; verifikasi overlap sebelum menggabungkan.
- Pada sampel penjualan_produk, F/G/H ditandai sebagai tampilan metrik yang sama; jangan menjumlah ketiganya. Ketentuan ini tidak otomatis berlaku pada workbook produksi.
- Judul kolom dapat berulang, misalnya ANALISIS; identifikasi dengan posisi kolom, bukan nama saja.
- Pada pembacaan rentang penuh, baris formula dapat menghasilkan nol/panah meskipun tanggal dan akun kosong. Filter memakai kunci tanggal/akun yang sah, bukan sekadar ada nilai sel; jangan menganggap kapasitas grid sebagai jumlah transaksi.

## Laporan PDF perbandingan mingguan
- Muat skill pdf, lalu baca referensi tabular-reports.md yang ditautkan oleh skill pdf; itu bukan berkas pendukung lokal laporan-marketing. Jika periode relatif tidak tersedia dan sumber menawarkan dummy periode lain, minta keputusan pengguna sebelum menggantinya; ungkap periode awal dan pengganti pada PDF.
- Bekukan snapshot pembacaan terbaru, hitung tabel dan narasi dari dataset yang sama, lalu rekonsiliasi omzet/iklan mingguan dengan snapshot akun. Laba di teks detail harus disebut laba tercatat sumber, bukan laba bersih terverifikasi.
- Letakkan tabel sebelum analisis terkait. Rata kanan hanya sel angka; kolom tindakan, definisi dan metodologi rata kiri. Tampilkan rentang minggu, satuan, definisi pembagi dan label simulasi pada setiap halaman.
- Abaikan baris formula tanpa kunci; jangan mengubah kesamaan volume pcs dengan pesanan pada fixture menjadi aturan bisnis produksi.
- Periksa kesesuaian generator workspace dengan manifest format sebelum digunakan; nama script atau keberhasilan build tidak menjamin semua bagian/aturan terbaru sudah diterapkan. Jalankan dependensi PDF melalui environment documents sesuai skill pdf. Bekukan snapshot yang benar-benar diambil untuk laporan tersebut; snapshot/spillover sementara yang hilang perlu diambil ulang, bukan direka.
- Validasi jumlah halaman dan teks/total, render halaman, periksa tampilan tabel padat dan halaman akhir. Jangan hanya mengandalkan keberhasilan build atau lint interpreter yang berbeda.
- Jangan menyalin data pribadi pelanggan atau credentials ke skill; simpan definisi struktur, bukan dump transaksi.

## Laporan lengkap lintas kelompok

Untuk laporan Selvi, Emil dan Nikmah sekaligus, baca `references/laporan-lengkap.md`. Periksa semua bagian format pada PDF tiap kelompok sebelum membuat cover dan menggabungkan. Validasi hasil final, bukan hanya keberhasilan proses atau ringkasan subagent.

## Verifikasi hasil
- Setiap tab/kolom yang disebut sudah dibaca atau ditandai hanya terinventarisasi.
- Total dan deduplikasi dihitung dengan tool; pembagi nol/tidak tersedia tidak menjadi angka palsu.
- Periode, satuan, granularitas, dan status dummy tercantum.
- Tidak ada perubahan Sheets tanpa permintaan pengguna. Jika nanti diminta menulis, batasi range, lindungi formula, lalu baca kembali target persis sebelum menyatakan berhasil.
- Simpan skill baru di `skills/laporan-marketing/`; gunakan skill_manage dan periksa path hasilnya. Jangan menaruh pengetahuan bisnis di direktori internal profil Hermes.
