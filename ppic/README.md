# Silmi PPIC — workspace Hermes v2

Pemantauan produk menggunakan satu kolom Keterangan, Batas Minimal opsional dan indikator restock dinamis. Format structured lama tetap didukung.

1. Cadangkan folder ppic lama, ekstrak/merge folder ppic v2. Pertahankan konfigurasi operator yang sudah diisi.
2. Pastikan patch Laravel restock terpasang (migration dan GetRestockIndicatorTool). Daftarkan get_restock_indicator pada allowlist Hermes, ikuti references/hermes-profile.md.
3. Sheet cukup Keterangan | Batas Minimal (opsional). "Silmi Family Black ukuran S,M,L" memilih semua jenis yang cocok. Model harus jelas; omitted atribut = ALL. Format lama juga bisa digunakan melalui auto/structured.
4. Isi knowledge/watchlist-source.yaml dengan sumber/tab/range/mapping dan tool baca aktual. Default monitor_mode=restock, batas manual opsional basis stok_total (v1), bisa diatur basis stok_efektif_sekarang.
5. Perintah uji: "Jalankan monitoring PPIC dari Google Sheets yang dikonfigurasi dan laporkan indikator restock serta batas minimal manual bila ada."
6. Lihat report-format/test-scenarios. Script classifier manual lama dan tes dipertahankan.

Workflow: Sheets → parse selector → fuzzy model → get_restock_indicator sekali per model (seluruh halaman) → filter semua SKU sesuai deskripsi → deduplikasi → laporan. Fuzzy SKU hanya bila butuh pembeda; exact restock jika diperlukan. No ERP/Sheet writes. Tidak ada perubahan migration, konektor live atau jadwal otomatis. Uji integrasi asli sebelum penggunaan produksi.
