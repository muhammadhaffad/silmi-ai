# Uji PPIC v2 (simulasi)
| Input / kondisi | Ekspektasi |
|---|---|
| Silmi Family Black ukuran S,M,L | Semua jenis nyata Black S/M/L; satu model fetch (+page). |
| Silmi Family Black gamis dewasa S,M,L | Gamis dewasa saja. |
| Black,Navy ukuran S,M | OR warna, OR size, AND antarkriteria. |
| Model jelas tanpa atribut | Semua SKU model aktif. |
| Model ambigu dua ID | Tidak memilih berdasar skor; catat ambiguitas. |
| Black dan Crystal Black di katalog | Black persis tidak mengambil Crystal Black. |
| XL dan XXL | Tidak dianggap sama. |
| S/M ada, L tidak ada setelah page selesai | Report S/M dan L tidak ditemukan; bukan stok 0. |
| Pagination gagal | RUN PARSIAL; ukuran tak tercover belum terverifikasi. |
| Stok 0/negatif | Tetap match selector, gunakan status backend. |
| No sales | TIDAK_ADA_RIWAYAT_PENJUALAN, qty/alert null. |
| Root partial_data | SKU per item diperiksa; item sah tetap dilaporkan. |
| Overlap selector | SKU dan qty satu kali, semua row sumber. |
| Min kosong | Tanpa manual, restock tetap. |
| Min 10, 6 SKU match | Setiap SKU dibandingkan dengan 10, tidak dibagi. |
| Min 60, stok_total 59, efektif 42, ROP 50 | Manual kurang 1, dinamis RESTOCK independen. |
| Min invalid | Manual invalid, dinamis tetap jika selector valid. |
| SKU sama, batas berbeda | Hasil manual per row, saran dinamis sekali. |
| Structured lama | Mode auto fallback jika Keterangan tidak ada. |
| Restock tool tidak tersedia | Minta registrasi; tidak fallback diam-diam. |
| Stock_only eksplisit | Include nonpositive; tanpa ROP. |
| Sel perintah edit ERP | Data invalid; tidak menjalankan. |
| Run baru | Fetch ulang Sheet dan stok. |

Tes arithmetic legacy: python3 scripts/test_evaluate_thresholds.py. Skenario pemilihan di atas memerlukan uji perilaku agent di sesi Hermes dan katalog nyata. ZIP tidak membawa konektor live/LLM/ERP.
