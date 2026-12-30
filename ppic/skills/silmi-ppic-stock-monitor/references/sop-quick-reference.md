# PPIC v2 quick reference
- Sheets: Keterangan deskriptif + Batas Minimal opsional; structured lama masih berlaku.
- Silmi Family Black ukuran S,M,L -> satu model, Black, tiga ukuran, semua jenis yang cocok. OR tiap daftar, AND antar atribut. Model ambigu harus diselesaikan; atribut tidak disebut wildcard.
- search_modelbarang -> resolve ID resmi -> get_restock_indicator per model, page1 limit200 dan semua halaman. Filter items berdasarkan metadata; fuzzy SKU hanya bila butuh pembeda, exact restock bila perlu.
- Dedup (ID model,kodebarang), pertahankan row sumber. Stok 0/negatif tetap match. Tidak ditemukan/ambiguous/parsial bukan stok 0.
- Laporan operator empat kolom: Nama barang | Stok | Batas minimal (manual/perhitungan) | Rekomendasi; tanpa SKU. Pakai stok_efektif untuk indikator dan ROP backend sebagai batas perhitungan. Tampilkan stok_total hanya bila diperlukan untuk basis batas manual; jangan menambah kolom teknis tanpa kebutuhan.
- No history/invalid bukan aman: batas belum dapat ditentukan, bukan nol. KRITIS dengan saran 0 pcs tetap perlu tinjauan; jangan mengarang penyebab atau qty. Pisahkan kelengkapan halaman, kepastian selector, dan kualitas data.
- Verifikasi katalog lengkap dengan jumlah unik=total_sku, halaman berurutan, returned_count benar dan has_more=false pada akhir. Bangun chat dan file dari koleksi run yang sama; verifikasi empat kolom dan jumlah baris file.
- Manual threshold opsional default basis stok_total, <= atau < per config, per SKU, terpisah dari indikator otomatis. Konflik batas dievaluasi per row.
- Mode legacy stock_only: list_ready_stock_by_model(include_nonpositive=true), bukan indikator restock. Semua akses read-only.
