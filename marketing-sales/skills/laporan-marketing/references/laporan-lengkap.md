# Membangun laporan lengkap Selvi, Emil, dan Nikmah

- Baca ulang knowledge/format-laporan.md dan tetapkan daftar bagian wajib sebelum membangun PDF. Format saat ini memuat 6 bagian Selvi, 3 Emil dan 9 Nikmah; jangan menyamakan jumlah halaman dengan jumlah bagian.
- Ambil sumber terbaru dalam kelompok independen. Bekukan snapshot dengan waktu/range/provenance; gunakan output spill yang sudah tersimpan daripada memanggil ulang API. Snapshot normalisasi harus tetap mempertahankan definisi dan cakupan sumber.
- Bangun kelompok secara modular agar ekstraksi dan analisis berat dapat dipisahkan. Generator workspace: scripts/buat_laporan_selvi_manual.py, scripts/buat_laporan_emil_lengkap.py, dan scripts/buat_laporan_nikmah_lengkap.py. Jalankan menggunakan environment documents yang benar-benar dapat mengimpor dependensi; diagnostik interpreter default bukan bukti kegagalan runtime documents.
- Periksa seluruh bagian Selvi, termasuk konsinyasi, sebelum menyebutnya lengkap. Terapkan prefix target '--' diulang kedalaman-1; level 1 tanpa prefix.
- Pada Emil, master customer/model bukan peserta aktif; rekap dan histori bukan poin tambahan. Label kategori Omset pada poin bulanan tetap poin, bukan rupiah.
- Pada Nikmah, jangan memaksakan followers/etalase atau statistik video snapshot menjadi delta mingguan. Keluarkan affiliate di luar periode. Uji formula rasio/komponen biaya sumber tanpa mengklaim tarif pajak atau laba bersih telah diaudit.
- Setelah bagian selesai, validasi file PDF sebenarnya dan judul bagian pada masing-masing PDF SEBELUM menambahkan cover/daftar isi. Cover yang menyebut judul tidak boleh membuat uji bagian hilang tampak lolos.
- Gabungkan menggunakan scripts/gabung_laporan_marketing.py dengan argumen Selvi PDF, Emil PDF, Nikmah PDF, dan path PDF final. Ambil jumlah halaman dari file asli, pertahankan ukuran halaman lebar, tambahkan bookmark kelompok dan nomor halaman global.
- Validasi ulang PDF final: jumlah halaman = cover + semua bagian, label simulasi pada setiap halaman, nomor global, batas glyph/teks, tautan sumber dan urutan kelompok. Render dan tinjau cover, layout baru/padat, serta halaman terakhir; keberhasilan merge tidak menggantikan pemeriksaan isi.
- Jika memakai subagent, minta path artifact dan verifikasi sendiri file/teks/layout sebelum menyatakan sukses. Laporan tidak boleh berhenti pada hasil bagian atau janji penggabungan.
