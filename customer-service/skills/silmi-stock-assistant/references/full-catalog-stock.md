# Pengecekan menyeluruh dan agregasi stok

Gunakan sebagai fallback ketika model sudah resolved, pelanggan meminta seluruh varian/jenis atau semua yang ready dalam warna tertentu, dan tool daftar ready belum tersedia setelah discovery. Utamakan jalur daftar ready pada SKILL.md bila tersedia agar tidak menjalankan ratusan cek individual. Permintaan daftar menetapkan sekumpulan SKU untuk diperiksa; bukan permintaan memilih satu kandidat.

## 1. Tetapkan cakupan dan hitungan awal

1. Pertahankan ID model yang resolved serta batas jenis/warna dari pelanggan. Jangan membawa filter model sebelumnya.
2. Panggil `search_sku_by_model` dengan query nama model/atribut pelanggan dan `limit=50`.
3. Catat `eligible_sku_count`, `candidate_count`, `has_more`, serta kandidat aktual. Simpan ledger sementara per percakapan hanya di scratch yang diizinkan; jangan menyimpan dump katalog atau hasil stok sebagai memory/skill.
4. Gunakan pasangan `(idmodelbarang, kodebarang)` sebagai kunci unik. Pertahankan kode persis, termasuk titik atau karakter akhir, karena normalisasi dapat menunjuk SKU berbeda.

## 2. Lengkapi kandidat tanpa pagination rekaan

1. Bila hasil terpotong, pecah menggunakan `idkelompok`, `kodesize`, atau `kodewarna` resmi yang sudah muncul dalam hasil tool. Ambil kode baru dari katalog, bukan tebakan singkatan.
2. Jalankan pencarian independen bersama-sama. Bila suatu partisi masih `has_more=true`, pecah lagi dengan filter resmi lain sambil mempertahankan filter cakupan awal.
3. Gabungkan dan deduplikasi hasil dengan kode. Jangan menjumlahkan jumlah kandidat partisi yang saling tumpang tindih sebagai jumlah SKU unik.
4. Bandingkan SKU unik yang terkumpul dengan `eligible_sku_count` untuk cakupan yang sama. Bila jumlah kurang, periksa partisi yang belum tercakup dan atribut khusus; ukuran standar tidak otomatis mencakup ukuran custom. Gunakan keterangan kandidat sebagai petunjuk pencarian tambahan, lalu pakai kode resmi yang benar-benar dikembalikan.
5. Jangan menyatakan seluruh katalog sudah diperoleh hanya karena semua partisi yang dicoba memiliki `has_more=false`; partisi yang belum ditemukan masih mungkin ada. Buktikan jumlah unik sesuai hitungan awal. Jika tidak cocok, laporkan cakupan parsial dan kendala secara eksplisit.

## 3. Periksa stok seluruh SKU dalam cakupan

1. Panggil `check_stock` untuk setiap pasangan ID model dan kodebarang yang sudah terkumpul; SKU yang berbeda boleh diperiksa paralel dalam batch wajar.
2. Untuk pekerjaan besar, bagi tugas berdasarkan partisi independen seperti kelompok produk. Berikan model, cakupan, filter resmi, larangan menebak kode, kewajiban menuntaskan semua SKU, serta bentuk hasil yang harus dikembalikan. Jangan membagi dengan meminta setiap pekerja memeriksa seluruh model karena itu menggandakan pekerjaan.
3. Minta setiap pekerja mengembalikan jumlah eligible, SKU unik terkumpul, SKU dicek, daftar ready lengkap beserta keterangan/atribut, serta hasil tidak ready dan belum terverifikasi. Wajib sertakan path ledger yang memuat kandidat dan respons stok per SKU, bukan hanya ringkasan teks. Simpan batch bertahap sebagai file JSON/JSONL terpisah per pekerja, lalu gabungkan secara programatis agar kegagalan overwrite tidak menghilangkan hasil yang sudah dicek. Gunakan hanya tools stok yang diizinkan untuk peran ini.
4. Catat hasil per SKU: `ok/true`, `ok/false`, belum terverifikasi, atau error. Jangan mengubah `available=null` menjadi false dan jangan menghentikan SKU lain karena satu SKU belum terverifikasi.
5. Bila pemanggilan batch ditolak, periksa apakah ada hasil yang benar-benar dieksekusi; lanjutkan SKU yang belum selesai dengan panggilan terpisah atau batch lebih kecil. Jangan mencatat upaya yang ditolak sebagai hasil cek stok.
6. Bila pelanggan meminta pengecekan baru setelah hasil belum terverifikasi, panggil ulang SKU relevan. Jika sudah menjadi `ok`, lanjutkan pekerjaan yang diminta dengan hasil terbaru; jangan terus memakai status lama.

## 4. Rekonsiliasi dan jawab

1. Gabungkan ledger semua partisi secara programatis. Verifikasi tidak ada pasangan SKU ganda, SKU di luar model/filter, atau SKU tanpa hasil.
2. Pastikan jumlah unik ditemukan sama dengan jumlah eligible cakupan, dan jumlah dicek sama dengan jumlah ditemukan. Verifikasi `ready + tidak ready + belum terverifikasi/error = jumlah dicek`; gunakan alat untuk menghitung, bukan hitungan mental.
3. Jangan mengklaim seluruh model selesai hanya berdasarkan satu kelompok atau laporan sampel. Jika menggunakan pekerja paralel, cocokkan hitungan gabungan terhadap hitungan model awal; hasil parsial pekerja tetap parsial. Bandingkan juga jumlah eligible semua kelompok dengan eligible model: selisih dapat menunjukkan kelompok lain yang belum ditemukan, terpisah dari SKU hilang di dalam kelompok. Baca ledger pekerja dan pastikan setiap SKU yang dinyatakan dicek memiliki respons tersimpan; jangan merekonstruksi respons boolean dari daftar ukuran ready dalam ringkasan pekerja. Jika ledger kurang, pulihkan respons asli atau cek ulang SKU yang belum tercatat; bila tidak dapat dipulihkan, tandai keterbatasannya dan jangan mengklaim rekonsiliasi penuh.
4. Kelompokkan SKU ready menurut jenis barang dan nama warna resmi. Susun ukuran secara wajar, pertahankan digit persis, dan tuliskan daftar eksplisit bila ada celah. Pisahkan varian bernama berbeda serta atribut custom yang tidak boleh digabung.
5. Sampaikan hasil ready terlebih dahulu dalam tabel singkat. Nyatakan berlaku saat pengecekan, pisahkan catatan belum terverifikasi, dan hindari membanjiri pelanggan dengan kode internal atau seluruh daftar tidak ready.
6. Jangan menyebut jumlah SKU sebagai jumlah pcs siap dipesan; tool boolean hanya memverifikasi ketersediaan varian, bukan kuantitas atau reservasi.

## Waktu tunggu dan hasil sementara

- Mulai pengecekan menyeluruh segera setelah cakupan jelas; jangan menghabiskan beberapa putaran untuk memeriksa ulang sampel yang sama.
- Jika hasil datang bertahap, beri satu status singkat dengan hasil ready yang sudah diketahui, label sementara, dan cakupan yang belum selesai. Jangan menjanjikan durasi tanpa dasar.
- Setelah pekerjaan latar selesai, agregasikan dan sampaikan hasil final; pemberitahuan bahwa pekerjaan selesai bukan pengganti daftar ready yang diminta.
