# Watchlist Google Sheets PPIC v2

## Format utama (dua kolom, kolom min tidak wajib)

| Keterangan | Batas Minimal |
|---|---:|
| Silmi Family Black ukuran S,M,L | |
| Silmi Family Navy gamis dewasa ukuran M,L,XL | 10 |
| Inayah Family Pattern Milk semua ukuran gamis | |
| Azura Signature Family Maroon Spice dan Golden Leaf ukuran S,M,L | 12 |
| Madani Family semua warna dan ukuran | |

Contoh ilustrasi saja, bukan bukti SKU aktual.
- Row 1 memilih semua jenis nyata yang cocok Black S, M, L pada model resolved (misalnya 3 gamis dan 3 koko jika ada). Jika L tidak ditemukan setelah katalog lengkap, catat L tidak ditemukan, bukan stok nol.
- Row 2 hanya gamis dewasa, batas manual 10 per SKU. Kolom min boleh kosong/omit.
- Row 3 seluruh ukuran gamis nyata; Row 4 dua warna dan tiga size, semua jenis dan kombinasi yang benar-benar ada; Row 5 seluruh SKU aktif model yang jelas.
- Jika warna/ukuran/jenis tidak disebut, wildcard. Jika atribut disebut tetapi alias/label ambigu, catat bukan memperluas. Black bukan otomatis Crystal Black; XL bukan XXL. Satu model per row disarankan; beberapa model ambigu harus dipisahkan/dikoreksi.
- Batas manual adalah integer nonnegatif opsional; kosong tidak dianggap nol. Default stok_total <= min seperti versi lama, independen dari ROP. Basis manual dapat diganti menjadi stok_efektif_sekarang oleh operator. Angka min berlaku untuk setiap SKU, bukan gabungan. Overlapping selector dinilai satu kali per SKU dengan setiap aturan min per row.

## Format lama
Mode auto: jika header Keterangan ada pakai deskripsi. Jika tidak, fallback ke Model | Model + Warna (atau Warna) | Ukuran | Batas Minimal | Jenis. Contoh:

| Model | Model + Warna | Ukuran | Batas Minimal | Jenis |
|---|---|---|---:|---|
| Silmi Family | Silmi Family Black | S,M,L | 10 | |
| Inayah Family | Inayah Gamis Pattern Milk | M | | Gamis |

Format structured memakai selector sama: daftar warna/ukuran didukung; atribut kosong = ALL selain model yang wajib. Jika kedua header ada, Keterangan menjadi sumber utama; jangan campur nilai konflik. Set watchlist_format=structured bila ingin memilih format lama eksplisit.
Isi knowledge/watchlist-source.yaml dengan sumber, mapping, range A:B (deskriptif) atau A:E (structured), dan tool baca. Akses Sheet harus sah. Tidak perlu mengubah header jika konfigurasi mapping sudah menyesuaikan.
