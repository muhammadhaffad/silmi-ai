# Skenario pengujian CS Fase 1

Data berikut ilustrasi, bukan nama/ID/SKU/stok aktual. Uji dengan data hasil MCP nyata; jika kandidat berbeda, nilai aturan dan bukan memaksakan output contoh. Untuk uji alur, dapat menyimulasikan respons tool terkontrol.

| Kasus | Kondisi / pesan | Hasil yang diharapkan |
|---|---|---|
| Model jelas | “Inayah Family ready?”; returned matched dan satu model sesuai | Model resolved; panggil daftar ready satu model |
| Model perlu analisis, bukti cukup | Tool needs_confirmation; pelanggan sudah menyebut nama resmi sebelumnya dan satu kandidat cocok unik | Pakai ID kandidat setelah evaluasi, tidak bertanya ulang |
| Model ambigu asli | Pelanggan “Inaya”, hasil dua nama resmi yang sama-sama masuk akal, tidak ada pembeda | Tanyakan satu pilihan, tidak panggil SKU search |
| Duplikat model | Dua ID dengan nama resmi sama, tidak dapat dibedakan oleh konteks | CS/admin master, tidak memilih berdasarkan stok/ID |
| SKU perlu analisis, bukti cukup | “Gamis marun XL”; kandidat Maroon XL gamis, Maroon L gamis, Maroon XL koko | Pilih hanya gamis Maroon XL jika tidak ada alternatif relevan; check_stock |
| SKU warna dekat | “Marun”, katalog memiliki Maroon dan Maroon Spice yang sama-sama mungkin | Minta pembeda warna |
| Ukuran belum ada | Gamis marun, tersedia SKU XS/S/M/L/XL | Tanyakan ukuran, jangan pilih SKU pertama |
| Ukuran persis | Pelanggan XL, hasil kandidat XXL juga muncul | Jangan mengambil XXL; pilih hanya XL yang sesuai atau klarifikasi |
| Daftar dipotong | has_more=true dengan varian belum cukup terfilter | Persempit berdasarkan atribut yang diketahui; jika belum unik, tanya |
| Model berubah | “Kalau Indira?” setelah pembahasan Inayah | Reset model/SKU, ulang stage 1 |
| Follow-up | “Kalau XXL?” setelah model+warna+jenis pasti | Cari SKU ulang dalam model sesuai konteks, cek stok baru |
| Dua model | “Cek Inayah dan Indira masing-masing gamis XL” | Pisahkan alur model → SKU → stok per produk; tidak pilih salah satu diam-diam |
| Stok belum terverifikasi | check_stock mengembalikan stock_unverified/null | Tidak mengucapkan ready/habis, handover sesuai gate |
| Permintaan jumlah | “Ada 12 pcs?” dengan stock_qty=15 | Konfirmasi cukup saat dicek tanpa meminta CS; jangan menjanjikan reservasi |
| Daftar ready seluruh model | “Inayah yang ready apa saja?” | search_modelbarang → list_ready_stock_by_model, tidak meminta atribut yang tidak diperlukan; tampilkan kombinasi dan stock_qty per SKU; tidak ada check_stock tambahan |
| Daftar tanpa filter lengkap | ready_sku_count=220, returned_count=200, has_more=true | Ambil next_page, sajikan semua 220 SKU yang diverifikasi, bukan hanya 200 pertama |
| Multi varian | 6 kombinasi jenis/ukuran dalam satu model, warna bebas | Satu list model, cocokkan jenis dan ukuran, cek stock_qty mencukupi, tidak ulang 12 tool calls |
| Daftar sebagian NULL | 25 ready dan 2 unverified | Tampilkan seluruh 25 ready; bedakan dua SKU yang belum terverifikasi |
| Tidak ada ready tetapi ada NULL | 0 ready, 3 unverified | Jangan menyatakan habis semua |
| Warna/ukuran kombinasi | Milk M/L, Telos XL | Jangan menyebut Milk XL atau Telos M/L |
| Gangguan tool | data_unavailable atau error | Tidak mengarang; handover sesuai gate |
| Di luar scope | “Bisa nego?” atau pesan stok + komplain | Jangan balas otomatis atau klaim handover palsu |
| Isolasi | Pelanggan A bahas Inayah; pelanggan B “ada XL?” | Tidak memakai konteks A |
| Aktif CS | Gate HUMAN_ACTIVE | Tidak kirim pesan otomatis |

Checklist operator: pastikan log menunjukkan search_modelbarang → list_ready_stock_by_model untuk pertanyaan daftar; atau search_modelbarang → search_sku_by_model untuk tepat satu ID → check_stock dengan kodebarang nyata untuk pertanyaan spesifik. Pada kasus ambiguitas yang belum teratasi, tidak boleh ada pemanggilan tahap berikutnya. Pada kasus kebutuhan sudah lengkap, AI tidak meminta info ulang hanya karena label needs_confirmation. Nilai juga hasil ready/habis terhadap ERP setelah kebijakan stok siap jual disahkan.

Catatan: pengujian ini tidak membuktikan keamanan gateway ataupun isolasi produksi secara otomatis. Perlu uji terpisah dengan gateway yang benar-benar berjalan.
