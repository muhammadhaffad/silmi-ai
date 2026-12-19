# Referensi MCP — Silmi Customer Service

Kontrak ini mengikuti paket Laravel MCP yang menggunakan schema PostgreSQL `ai_agent`, koneksi default, dan endpoint `/mcp/silmi-cs`. Nama tool di Hermes dapat memiliki prefiks server; cocokkan nama, deskripsi, dan schema tool aktual. Jangan memakai tool milik Silmi Ecoll internal.

## 1. search_modelbarang

Input:
- `query`: sebutan model dari pelanggan, maksimum 160 karakter/12 kata.
- `limit`: integer 2–20, default 5.

Output penting:
- `status`: matched, needs_confirmation, not_found, invalid_query, data_unavailable (lapisan Laravel).
- `resolved_model_id`: integer jika matched, null bila model belum diputuskan langsung oleh database.
- `best_score`, `second_score`, `candidate_count`, `has_more`, `candidates` (bila tersedia).
- Per kandidat: `idmodelbarang`, `namamodel`, `score`, `match_type`, `matched_input`, `matched_model`.

`needs_confirmation` berarti keputusan perlu contextual reasoning. AI boleh menggunakan ID salah satu kandidat hanya bila bukti dari pelanggan dan data tool menentukan tepat satu model. Benturan yang tidak dapat diselesaikan harus ditanyakan; jangan menggunakan SKU stage sebagai alat untuk memilih banyak model.

Contoh:

```json
{"query":"Inaya Family","limit":5}
```

## 2. search_sku_by_model

Input wajib:
- `idmodelbarang`: integer model yang telah resolved dari tahap 1 dan konteks.
- `query`: nama/atribut SKU, maksimum 160 karakter/12 kata.
- `limit`: integer 2–50, default 10.

Filter opsional, exact dan hanya jika kode sudah diketahui/terverifikasi:

| Field | Tipe | Maks. panjang |
|---|---|---:|
| kodewarna | string | 5 |
| kodesize | string | 5 |
| idunit | string | 6 |
| jenis | string | 1 |
| kodemodel | string | 10 |
| idkelompok | integer | — |

Output penting:
- `status`: exact_name_match, needs_sku_confirmation, model_not_found, no_matching_sku, no_relevant_sku, invalid_query, data_unavailable.
- `resolved_sku`: kodebarang pada unique exact name match, null pada hasil ambigu.
- `eligible_sku_count`: jumlah SKU yang memenuhi ID model serta filter exact.
- `candidate_count`: jumlah SKU yang lolos ranking relevansi (dapat lebih kecil dari eligible).
- `has_more`: ada kandidat ranking lain di luar limit.
- Per kandidat: `kodebarang`, `kodemodel`, `keterangan`, `kodewarna`, `kodesize`, `jenis`, `namawarna`, `namasize`, `namaunit`, `namakelompok`, `idunit`, `idkelompok`, `idmodelbarang`, `score`, `match_type`, `covered_words`, `query_word_count`, `unmatched_words`, `fuzzy_words`.

Hasil dapat belum memutuskan SKU walaupun pelanggan sudah menyebut semua atribut; AI harus meninjau kandidat sebelum bertanya. Pastikan keunikan dan kesesuaian atribut. Jika perlu, persempit menggunakan kode resmi yang benar-benar dikembalikan tool. Jangan menebak kode ataupun memperlakukan `candidate_count=1` sebagai jaminan.

Contoh penggunaan (ID ilustrasi):

```json
{"idmodelbarang":101,"query":"Inayah Family Gamis Marun XL","limit":10}
```

## 3. check_stock

Input:
- `idmodelbarang`: integer dari model resolved.
- `kodebarang`: string persis dari kandidat SKU resolved, maksimal 30 karakter.

Output:
- `status`: ok, stock_unverified, sku_not_found, data_unavailable.
- `available`: true/false hanya bila status ok; null jika tidak diketahui.
- Metadata model/SKU/varian yang dicek. `stock_qty` adalah jumlah unit siap jual terverifikasi (nol untuk stok nonpositif), null saat stok tidak terverifikasi. Trait QueriesProductCatalog tidak meneruskan stok mentah.

**Kebijakan stok:** pada implementasi sebelumnya `SILMI_AI_GUDANG_UTAMA_IS_SELLABLE=false` secara default. Jangan mengubah konfigurasi ini dari agent. Operator perlu memverifikasi apakah `konfeksi.ms_barang.stok` benar-benar merupakan stok siap jual, baru boleh mengaktifkannya. Jika belum, hasil `stock_unverified` tidak mengizinkan klaim ready/habis. Jumlah unit per SKU tersedia di stock_qty ketika terverifikasi. Pengecekan tidak mencadangkan stok.

Contoh (ID dan SKU ilustrasi):

```json
{"idmodelbarang":101,"kodebarang":"SKU001"}
```

## 4. list_ready_stock_by_model

Gunakan untuk pertanyaan daftar SKU ready, banyak varian, atau warna bebas dalam satu model; bukan pencarian satu SKU yang belum diketahui. Tidak memakai ranking fuzzy atau limit dari search_sku_by_model. Satu query memeriksa seluruh SKU aktif dalam ID model.

Input:
- `idmodelbarang`: integer positif, yang sudah resolved.
- `page`: integer 1–10000, default 1.
- `limit`: integer 1–200, default 200, pertahankan konsisten selama pagination.

Output:
- `status`: ok, stock_unverified, no_sku, model_not_found, data_unavailable.
- `idmodelbarang`, `namamodel`, `total_active_sku`.
- `ready_sku_count`: jumlah SKU stok positif terverifikasi, null jika kebijakan stok belum disahkan.
- `unavailable_sku_count`: jumlah SKU stok <= 0 terverifikasi, null jika kebijakan belum disahkan.
- `unverified_sku_count`: jumlah SKU dengan stok NULL, atau seluruh SKU jika kebijakan belum disahkan.
- `page`, `limit`, `returned_count`, `has_more`, `next_page`.
- `ready_items`: per SKU ada kodebarang, kodemodel, keterangan, namawarna, namasize, namakelompok, namaunit, jenis, stock_qty (integer positif). Jika label kosong, kode referensi dikirim sebagai pengganti; field null dihilangkan. ID model ada di tingkat atas; seluruh ready_items sudah berstatus tersedia.

Filter stock: seluruh SKU aktif dengan model aktif, `ms_barang.stok > 0`, hanya jika konfigurasi verified sellable aktif. Setiap halaman memiliki count seluruh model, bukan count halaman. Mengirim stock_qty tiap SKU yang terverifikasi siap jual. Jangan cek ulang SKU dalam respons yang sama. Jika has_more=true, baca page berikutnya hingga selesai. Bila data antarhalaman berubah atau hasil tidak lengkap, sampaikan batas cakupan.

Contoh (ID ilustrasi):

```json
{"idmodelbarang":101,"page":1,"limit":200}
```

## Penanganan data

Keempat tool read-only. Skor pencarian bukan keyakinan statistik dan bukan bukti stok. Kegagalan tool bukan hasil stok kosong. Jangan mengekspos detail teknis atau menjalankan SQL/tool lain. Jangan melakukan reservasi, order, pengiriman pesan, atau perubahan database dengan nama keempat tool ini.
