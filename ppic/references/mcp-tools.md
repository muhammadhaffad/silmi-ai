# Kontrak MCP — SilmiPPIC (read-only)

Endpoint dari paket SilmiPPIC: `/mcp/silmi-ppic`, PostgreSQL schema ai_agent. Fungsi stock lama ai_agent.ppic_check_stock dan ai_agent.ppic_list_stock_by_model; fungsi indikator baru ai_agent.ppic_restock_indicator. Jalur utama v2 adalah tool 5; tool 1–4 tetap untuk resolusi dan mode legacy. Tool Hermes dapat memiliki prefiks, discovery server dan schema asli sebelum panggil. Jangan memakai tool SilmiCustomerService karena stock_qty CS memakai gudang utama.

## Google Sheets (sumber watchlist)

Koneksi terpisah dari MCP PPIC. Nama server, nama tool baca dan parameter aktual bergantung konektor yang operator pasang. Tidak ada tool Google Sheets bawaan dalam ZIP ini. Gunakan hanya tool read-only untuk spreadsheet ID dan tab/range di konfigurasi. Jika tool berhalaman/truncated, ambil seluruh rentang. Jangan memakai tool create/update/clear atau meminta private key di chat. Jika sumber belum terhubung, beri pesan konfigurasi diperlukan.

## 1. search_modelbarang

Input query (nama model, maksimal 160 karakter/12 kata), limit integer 2–20 default 5.
Output: status matched / needs_confirmation / not_found / invalid_query / data_unavailable; resolved_model_id, candidates (idmodelbarang, namamodel, score, match_type, matched_input, matched_model), has_more.
Pilih ID kandidat unik berdasarkan bukti baris, bukan skor. Jika model belum dipastikan, jangan lanjut SKU. Contoh:
```json
{"query":"Inayah Family","limit":5}
```

## 2. search_sku_by_model

Input wajib idmodelbarang, query (model+warna+ukuran+jenis jika ada, maks 160 karakter/12 kata). Optional exact filter kodewarna, kodesize, idunit, jenis, kodemodel, idkelompok hanya jika didapat dari data nyata. Paket PPIC awal tidak memasang field limit pada schema tool (backend membatasi sampai 50); gunakan limit hanya setelah discovery memastikan tersedia.
Output status exact_name_match / needs_sku_confirmation / model_not_found / no_matching_sku / no_relevant_sku / invalid_query / data_unavailable; resolved_sku, candidate_count, eligible_sku_count, has_more, candidates dengan kodebarang, keterangan, namawarna, namasize, namakelompok, namaunit, jenis, kodemodel, kode resmi dan skor.
Exact search memilih SKU unik berdasarkan bukti. Selector multiproduk memilih semua metadata yang cocok dari katalog; fuzzy SKU hanya bantuan mapping. Ambigu bukan stok kosong.
```json
{"idmodelbarang":101,"query":"Inayah Family Gamis Pattern Milk M"}
```

## 3. check_stock

Input idmodelbarang (integer positif), kodebarang (SKU persis, maks 30 karakter).
Output status ok / model_not_found / sku_out_of_scope / sku_not_found / data_unavailable. Status tambahan tak dikenal harus dianggap belum terverifikasi. Saat ok:
- identity idmodelbarang + kodebarang, metadata model dan SKU
- stock_basis = "stok_total"
- stock_qty = stok_total; dapat positif, nol, negatif; tidak dipotong
- stok_gudang_utama dan stok dipisahkan dari total
- available = total > 0, bukan ready dijual.
- komponen stok, stokproyeksi (0), stokdropship, stokcacat, stokkonsinyasi, stokkeep, stokkeepdropship, stokkeepkonsinyasi, stok_total.
```json
{"idmodelbarang":101,"kodebarang":"SKU-001"}
```

## 4. list_ready_stock_by_model

Input idmodelbarang, page default 1, limit default 200 (1–200), include_nonpositive default false.
Untuk monitoring lengkap wajib **include_nonpositive=true**. Contoh:
```json
{"idmodelbarang":101,"page":1,"limit":200,"include_nonpositive":true}
```
Output status ok / model_not_found / no_sku_in_scope / data_unavailable; stock_basis, include_nonpositive, idmodelbarang, namamodel, total_active_sku, ready_sku_count, unavailable_sku_count, unverified_sku_count, stok_total_model, page, limit, returned_count, has_more, next_page, ready_items.
ready_items berisi kodebarang/metadata serta stok_gudang_utama, stock_qty dan stok_total beserta komponen; pada include_nonpositive=true daftar juga memuat total nol/negatif. Root stock_basis berlaku pada item. Jangan gunakan stok_total_model sebagai stok per SKU. ready_sku_count berarti jumlah SKU positif, bukan pcs. Jika item target hilang, cek exact; tidak muncul bukan stok 0.

## Definisi stok

stok_total = stokkeep + stokkeepdropship + stokdropship + stokproyeksi + stok + stokcacat + stokkonsinyasi.
stokproyeksi=0 karena sumber ERP yang disediakan tidak memiliki kolom tersebut; stokkeepkonsinyasi ditampilkan tapi tidak dijumlahkan. SKU aktif dalam cakupan unit infoleft >= 1 dan inforight <= 16. Jangan menghitung ulang total atau menggunakan gudang utama sebagai fallback.

Semua ID contoh ilustrasi. Akses query lewat MCP, tidak menggunakan SQL bebas. Tidak ada penambahan order, reservasi, perubahan Sheet, atau akses data CS.

## 5. get_restock_indicator (default v2)
Tool patch restock 26 Des 2026, dari silmi_ppic. Input idmodelbarang wajib, kodebarang optional exact; page=1, limit=200, confirmed_inbound_qty dan confirmed_inbound_eta hanya bila exact SKU dan operator telah mengonfirmasi proyeksi belum diterima. Omit kodebarang untuk model-wide dan seluruh SKU termasuk nol/negatif. Tidak ada include_nonpositive di tool ini.

Contoh: {"idmodelbarang":101,"page":1,"limit":200}

Root: status (ok, partial_data, model_not_found, no_sku, sku_not_found, sku_out_of_scope, invalid_parameters, data_unavailable/error), ID/nama model, as_of/timezone, lead_days/safety_days/target_days, sales_period_start/end, stock_basis=stok_efektif, total_sku, restock_alert_count, unverified_sku_count, no_sales_history_count, status_counts, page/limit/returned_count/has_more/next_page, **items** (bukan ready_items).

Per item: kodebarang/idmodelbarang/kodemodel/keterangan, kodewarna/namawarna, kodesize/namasize, namakelompok/jenis/idunit/namaunit; stok_gudang_utama, stok, stokdropship, stokkonsinyasi, stokcacat, stokkeep/dropship/konsinyasi, stok_total, stok_efektif_sekarang, stok_efektif, proyeksi; penjualan_7_hari/14_hari/30_hari, penjualan_hari_ini, penjualan_per_kanal, rata_rata_penjualan_harian, kebutuhan_lead_time, safety_stock, reorder_point, target_stok, days_of_stock, days_of_stock_efektif, estimasi_stok_saat_produksi_selesai, restock_status, restock_alert, rekomendasi_qty_restock, potensi_duplikasi_external_order, baris_penjualan_historis_invalid, risiko_habis_sebelum_proyeksi_masuk.
Status partial_data masih mungkin berisi item sah; periksa setiap item. No history/invalid bukan aman. stock_qty bukan field yang diandalkan tool restock. Gunakan stok_efektif untuk indikator backend, stok_total untuk batas manual default. 
Model-wide cukup satu call per model (+pagination) dan filter metadata semua selector. Exact bila perlu pembeda/hasil batch belum ada. Penjualan backend 7/14/30 hari kalender penuh dari validated isvalid=1 PO N/D, dropship, penjualan konsinyasi, retur sesuai sumber. Keep sudah net; tidak dihitung dua kali. Jangan mengubah parameter backend lewat prompt atau menulis ERP. Kelima tools read-only.
