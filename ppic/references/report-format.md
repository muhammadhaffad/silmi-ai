# Laporan PPIC v2
Judul MONITORING RESTOCK PPIC SILMI — [tanggal/jam WIB]. Sumber tab/range, mode, lead/safety/target dari backend, jumlah row, model resolved, SKU unik, alert dinamis, no history/invalid, alert manual per aturan. Label RUN PARSIAL jika perlu.

## Simulasi detail — bukan data nyata
Selector row 2: Silmi Family Black ukuran S,M,L tanpa jenis.
| Row | Produk/jenis/size | SKU | Total | Efektif | Jual 7/14/30 | ROP | Hari stok | Saran qty | Status | Min manual |
|---:|---|---|---:|---:|---|---:|---:|---:|---|---|
| 2 | Silmi Black Gamis S | DEMO-G-S | 10 | 5 | 35/70/150 | 50 | 1 | 65 | KRITIS | — |
| 2 | Silmi Black Koko S | DEMO-K-S | 10 | 0 | 14/28/60 | 20 | 0 | 28 | HABIS | — |
| 2 | Silmi Black Gamis M | DEMO-G-M | 59 | 42 | 35/70/150 | 50 | 8,4 | 28 | RESTOCK | — |
| 2 | Silmi Black Koko M | DEMO-K-M | 60 | 55 | 35/70/150 | 50 | 11 | 0 | MONITORING | — |
| 2 | Silmi Black Gamis L | DEMO-G-L | 85 | 80 | 35/70/150 | 50 | 16 | 0 | AMAN | — |
| 2 | Silmi Black Koko L | DEMO-K-L | 4 | 4 | 0/0/0 | 0 | — | — | TIDAK_ADA_RIWAYAT_PENJUALAN | — |

Tampilkan semua hasil; prioritas NEGATIF, HABIS, KRITIS, RESTOCK; status lainnya tetap dilaporkan. Null qty bukan 0. Jika menjumlah qty, sebut jumlah saran dari SKU yang menghasilkan rekomendasi dan jumlah SKU belum bisa diputuskan, jangan klaim lengkap. Deduplikasi SKU, simpan row sumber. Catat warning duplikasi, invalid penjualan, risiko inbound terlambat.

## Ambang manual tambahan
Row 3 "Silmi Family Black gamis M", min 60. SKU DEMO-G-M sudah masuk row 2: stok_total 59 -> manual kurang 1, dinamis RESTOCK (efektif 42, ROP 50). Dua status terpisah, SKU dan qty rekomendasi hanya dihitung sekali. Bila min berbeda di beberapa row, tampilkan setiap aturan/row. Jika basis manual disetel stok_efektif_sekarang, sebut pada judul dan jangan memakai stok_total.

## Perlu tindak lanjut
Per row: model ambigu/not_found, atribut tidak tercover setelah katalog lengkap, pagination parsial/atribut belum terverifikasi, tool unavailable, no history, stok invalid, min invalid, duplicate rows/conflict. S/M match tapi L tidak ditemukan -> report S/M dan L tidak terdaftar (jika page tuntas); jika page parsial tulis L belum diketahui. Tidak ada alert hanya untuk bagian yang terverifikasi; jangan klaim semua aman.
Mode stock_only eksplisit: stok_total dan manual threshold, bukan ROP.
