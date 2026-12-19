# Resep laporan lengkap dari format manual

## 1. Bekukan spesifikasi sebelum memilih generator

1. Baca ulang `knowledge/format-laporan.md`, lalu inventaris heading operasional tiap kelompok. Pertahankan urutan dan semua tambahan pengguna; jangan memakai daftar bagian dari revisi terdahulu.
2. Buat manifest berisi kelompok, bagian, sumber gid/range, bentuk tabel, kebutuhan grafik, aturan total, analisis dan status data. Satu keluarga input/raw/hitung/rekap adalah satu cakupan laporan, bukan beberapa transaksi tambahan.
3. Cocokkan manifest dengan generator yang benar-benar dibaca. Tambahkan bagian/kolom baru dan ubah aturan yang usang sebelum build; jangan hanya mengganti nama file PDF lama.
4. Pertahankan keluaran dan periode yang sudah disepakati untuk permintaan lanjutan, kecuali pengguna mengubahnya. Untuk cakupan lengkap, kerjakan seluruh kelompok dalam format; jangan diam-diam hanya menerbitkan kelompok yang generatornya sudah tersedia.

## 2. Ambil data yang sesuai bentuk pengukuran

1. Pilih sumber berdasarkan gid, periode dan status, bukan menganggap Copy of selalu arsip atau identik dengan tab asli. Baca input bertanggal, parameter periode dan rekap kanan secara terpisah.
2. Bekukan batch pembacaan serta sumber/range/waktunya. Agregasikan dengan kode, lalu rekonsiliasi histori terhadap rekap yang satu periode. Jangan memberi timestamp baru pada snapshot lama seolah telah dibaca ulang.
3. Pisahkan baris bertanggal/akun valid dari master dan baris formula tanpa kunci. Master adalah daftar referensi, bukan seluruh peserta aktif.
4. Bedakan arus, snapshot dan cohort. Followers/etalase memakai posisi awal/akhir; statistik video menurut minggu posting adalah cohort teramati saat ekstraksi, bukan delta engagement pada minggu posting. Jangan mengisi minggu yang tidak diamati dengan nol.
5. Kolom Kendala dapat berisi progres. Laporkan progres yang tersedia, tetapi tandai penyebab hambatan sebagai BELUM ADA DATA jika tidak dituliskan; jangan meminjam narasi bulan lain.

## 3. Terapkan aturan visual dan semantik pengguna

- Untuk produk baru Selvi, tampilkan tiga kelompok nominal dalam satu matriks: Mitra Kirim, Online Omset, Offline Toko, masing-masing W1–Wn dan Total. Gunakan pcs dalam analisis hanya bila masih diminta; jangan memasukkan kembali kolom pcs/keep yang telah dihapus dari tabel.
- Jika matriks terlalu lebar, gunakan halaman A3 landscape khusus melalui PageTemplate lalu kembali ke A4, atau bagi horizontal dengan identitas produk/minggu tetap. Footer harus memakai ukuran halaman aktual agar tidak salah posisi pada dokumen campuran.
- Jika label manual berbeda dari sumber, jelaskan pemetaannya. Setelah pengguna memperbaiki label, jangan mempertahankan catatan masalah versi lama. Satuan MITRA KEEP tidak dapat ditebak dari nama kolom.
- Bentuk label hierarki dengan `prefix = '--' * (depth - 1)`; tambahkan spasi hanya bila prefix tidak kosong. Level 1 tanpa awalan. Sajikan target, realisasi periode, delta mingguan dan analisis/keterangan pada baris yang sama. Verifikasi raw induk kosong vs realisasi langsung sebelum rollup; jangan menambahkan induk dan anak.
- Canvassing adalah timeline prospek: planning, deal dan kirim bukan transaksi baru terpisah. Omzet cabang yang mencakup order lain tidak seluruhnya dapat diatribusikan ke satu prospek.
- Tabel → grafik jika diperlukan → analisis langsung di bawah → sumber. Angka rata kanan; teks tindakan, metodologi dan penjelasan rata kiri. Gunakan header yang berulang bila tabel melintasi halaman.

## 4. Kerjakan per kelompok tanpa kehilangan gerbang akhir

1. Bila membagi pekerjaan paralel, tetapkan satu kelompok per pekerja dengan nama script, snapshot dan PDF parsial yang berbeda; berikan format, periode, status dummy dan sumber yang diperlukan.
2. Minta tiap pekerja mengembalikan path artefak, jumlah halaman, metrik utama, pemeriksaan yang telah dijalankan dan batas data. Verifikasi hasilnya sendiri sebelum menyatakan komponen siap digabung.
3. Periksa keberadaan bagian pada isi masing-masing PDF parsial, bukan hanya keberadaan judul dalam sampul/daftar isi. Bagian tanpa data tetap memuat penjelasan dan pihak yang perlu melengkapi.
4. Gabungkan hanya komponen yang lolos; terbitkan satu PDF akhir bila itulah permintaan pengguna. Hitung jumlah halaman dari PDF yang benar-benar dibangun, bukan konstanta rencana. PDF parsial dan status pekerjaan tidak boleh disebut laporan lengkap.

## 5. Verifikasi sebelum penyerahan

1. Uji label hierarki beberapa level, agregasi delta, target unik, rasio total pembilang/penyebut, serta rekonsiliasi antarblok yang setara.
2. Ekstrak teks PDF dan cocokkan manifest bagian, total yang diharapkan, label simulasi tiap halaman, satuan, sumber serta ketiadaan error Sheets. Cari isi di halaman operasional; jangan membiarkan sampul menutupi bagian yang hilang.
3. Render halaman pertama, tabel terpadat, layout baru, halaman A3, transisi antarukuran dan halaman akhir. Periksa juga batas koordinat teks untuk menangkap isi keluar halaman; pemeriksaan koordinat tidak menggantikan inspeksi visual.
4. Setelah penggabungan, hitung halaman ulang, periksa urutan kelompok, bookmark/tautan sumber serta penomoran global bila ditambahkan. Jangan mengklaim penggabungan berhasil hanya dari keberhasilan komponen.
5. Sampaikan path absolut artefak akhir, cakupan/periode dan batasan material secara singkat. Jika bagian paralel masih berjalan, laporkan status parsial saja dan tuntaskan verifikasi akhir setelah hasil tersedia.
