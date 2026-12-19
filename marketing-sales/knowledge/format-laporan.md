# Format Laporan Marketing-Sales

Dokumen ini menjadi acuan isi, urutan tabel, grafik, dan analisis laporan. Format sumber tetap mengacu pada [data-sources.md](data-sources.md). Ini adalah format laporan, bukan data realisasi atau perubahan Google Sheets.

## Ketentuan Umum

- Awal laporan memuat nama laporan, rentang tanggal/tahun, waktu pengambilan data WIB, sumber workbook/gid/range, status data, cakupan dan kelengkapan. Bedakan AKTUAL TERVERIFIKASI, BELUM TERVERIFIKASI, dan SIMULASI/DUMMY.
- Ikuti periode pengguna. Jangan menggantinya dengan periode contoh tanpa persetujuan. Label SIMULASI/DUMMY wajib terlihat pada setiap halaman laporan sintetis.
- Tulis rentang tanggal W1, W2, dan seterusnya. Default minggu adalah interval tujuh hari sejak tanggal awal periode; minggu terakhir dapat parsial. Jika ada kalender mingguan resmi, gunakan dan sebutkan.
- Pola W1–W4 di bawah bukan pembatas empat minggu. Tambahkan W5/minggu lain sesuai periode; jangan membuang sisa hari. Tandai minggu parsial dan gunakan hari observasi/rata-rata per hari jika perlu membandingkan laju.
- Urutan penyajian: **tabel → grafik bila relevan → analisis langsung di bawahnya → sumber**. Grafik Omset tetap disertakan sesuai permintaan; grafik lain dipakai bila menambah informasi.
- Sel `...` adalah placeholder, bukan angka nol. Isi dari sumber atau tulis `BELUM ADA DATA` beserta pihak yang perlu melengkapi. Nol sah berbeda dari kosong atau nol hasil formula pada tanggal tanpa observasi.
- Kolom mingguan untuk omzet/biaya/transaksi adalah **delta minggu tersebut**. Posisi kumulatif atau snapshot diberi label terpisah; jangan dijumlah ulang.
- Total periode untuk arus adalah jumlah delta; untuk snapshot gunakan posisi awal/akhir; untuk entitas unik lakukan deduplikasi; untuk rasio gunakan total pembilang/total penyebut. Jangan menjumlah persen, followers, target bulanan berulang, atau saldo.
- Capaian = realisasi/target. WoW = (minggu ini−minggu lalu)/minggu lalu. Pembagi nol/tidak tersedia ditulis `N/A` beserta alasan. Selisih dua persentase ditulis dalam **poin persentase**.
- Satuan wajib jelas: Rp, pcs, pesanan, orang/hitungan pengunjung, jam, poin, persen. Jangan menjumlah metrik yang satuannya berbeda atau sumber yang saling tumpang tindih.
- Pisahkan observasi angka, kendala yang dilaporkan, hipotesis penyebab, dan usulan tindakan. Catatan progres bukan bukti akar kendala; jangan meminjam kendala dari periode lain.
- Analisis mencakup perubahan, kontribusi, gap/risiko, batas data, dan tindakan **apa, siapa, kapan**. PIC/tenggat belum disepakati diberi label *usulan*; kelompok nama tab bukan verifikasi jabatan/PIC resmi.
- Tabel lebar boleh landscape/A3 atau dibagi horizontal dengan identitas/minggu yang konsisten. Angka rata kanan, teks rata kiri; jangan mengecilkan huruf sampai sulit dibaca. Ulangi header jika lintas halaman.
- Hitung dan rekonsiliasi dengan kode/tool; nyatakan jumlah baris/entitas yang diperiksa. Baris formula tanpa tanggal/akun bukan transaksi. Jangan menjalankan SAVE atau menulis Sheets untuk tugas pembuatan laporan.

### Aturan Hierarki Target — Revisi Pengguna

- Level 1 tanpa awalan: `NAMA TARGET INDUK`.
- Level 2: `-- NAMA CABANG`.
- Level 3: `---- NAMA SUBCABANG`.
- Level berikutnya: ulangi `--` sebanyak **kedalaman−1**, lalu satu spasi dan nama target.
- Ambil kedalaman dari level/path/parent yang terverifikasi, bukan nomor baris. Nama sama di cabang berbeda dibedakan memakai path/ID.
- Jangan membuat grand total induk+anak. Realisasi langsung, termasuk nol, tidak boleh ditimpa penjumlahan anak tanpa verifikasi aturan sumber. Jika induk dihitung dari anak, beri label hasil hitung.

# Laporan Selvi

## Omset

buatkan table seperti format begini:


|        |        | Pecapaian |         |       |
| ------ | ------ | --------- | ------- | ----- |
| Channel / nama target | Target (Rp) | W1 (Rp) | W2..dst | Total (Rp) |
| ..     | ..     | ..        | ..      | ..    |


|        |             | Pecapaian |         |       |
| ------ | ----------- | --------- | ------- | ----- |
| Channel / nama target | Target Ecer (Rp) | W1 (Rp) | W2..dst | Total (Rp) |
| ..     | ..          | ..        | ..      | ..    |


|        |           | Pecapaian |         |       |
| ------ | --------- | --------- | ------- | ----- |
| Channel / nama target | Target GP (Rp) | W1 (Rp) | W2..dst | Total (Rp) |
| ..     | ..        | ..        | ..      | ..    |

habis itu kasih grafik dan analisa

**Sumber:** keluarga OMSET gid `0` atau `841156468`, sesuai periode dan status data; tab asli dan Copy of tidak otomatis identik. Analisis capaian, gap, WoW, kontribusi channel, serta GP relatif terhadap omzet. Target bulanan dipakai sekali, bukan diprorata/dijumlah tanpa penjelasan. GP mengikuti definisi sumber, bukan otomatis laba bersih. Ecer mungkin bagian omzet; jangan menjumlah omzet+ecer+GP sebagai satu pendapatan. Target ecer nol menghasilkan capaian `N/A`.

## Program

buatkan table dengan format seperti ini:


|              |              |        | Pencapaian |          |       |
| ------------ | ------------ | ------ | ---------- | -------- | ----- |
| Nama Program | Jenis target | Target | W1         | W2 ..dst | Total |
|              |              |        |            |          |       |

habis itu analisa data dan analisa berdasarkan kendala pada masing-masing program

**Sumber:** gid `27687287` atau `1887877984`, sesuai periode. Jika target minimal dan maksimal berbeda, tampilkan keduanya. Pertahankan satuan tiap program: distributor, nominal Rp, atau satuan sumber; jangan membuat total lintas satuan. Bahas setiap program: capaian/gap, perubahan mingguan, status/kendala tertulis, dampak dan tindakan. Jika kolom Kendala hanya progres, tulis penyebab belum tersedia. Jangan menyimpulkan efektivitas tanpa biaya, margin, peserta unik dan pembanding.

## Penjualan Produk Baru

buatakn table dengan format seperti ini:


|        | Mitra Kirim (Rp) |            |       | Online Omset (Rp) |            |       | Offline Toko (Rp) |            |       |
| ------ | ---------------- | ---------- | ----- | ----------------- | ---------- | ----- | ----------------- | ---------- | ----- |
| Produk | W1               | W2 ... dst | Total | W1                | W2 ... dst | Total | W1                | W2 ... dst | Total |
|        |                  |            |       |                   |            |       |                   |            |       |

kemudian analisa antar Mitra (pcs) dst. itu

**Sumber:** gid `1117783370` atau `488578625`, sesuai periode. Pada PDF gunakan tiga header gabungan: Mitra Kirim (Rp), Online Omset (Rp), Offline Toko (Rp), masing-masing W1–Wn dan Total. Offline Toko dipetakan ke `OFFLINE / TOKO (OMSET)`.

Bandingkan nilai antarjalur, kontribusi produk dan laju mingguan. Pcs boleh dipakai sebagai konteks analisis bila tersedia, tetapi tidak ditambahkan kembali ke matriks nominal tanpa permintaan. Nilai/pcs bukan margin; satuan MITRA KEEP belum terverifikasi. Jangan menambahkan penjualan produk baru lagi ke omzet channel tanpa audit overlap.

## Silmi Galery Canvassing & Deal Seragam

buatkan table yang menjelaskan progress canvassing dan deal seragam

**Sumber:** gid `1812358078`.

| Minggu / rentang tanggal | Tanggal catat | Prospek / institusi | Tahapan | Progres / hasil tahapan | Tindak lanjut |
|---|---|---|---|---|---|
| ... | ... | ... | Tahapan sesuai sumber | ... | ... |

Analisis perpindahan tahap pada prospek yang sama, kebutuhan vs deal, kendala dan langkah berikutnya. Planning, deal, kirim dan pembayaran adalah tahap berbeda, bukan transaksi unik tambahan. Nominal cabang seragaman yang mencakup order lain tidak seluruhnya diatribusikan kepada satu prospek. Jangan menyamakan tanggal kirim dengan tanggal pengakuan omzet tanpa definisi sumber.

## Target Toko Breakdown

**Sumber:** Data Raw gid `647922216`, Laporan Target gid `1057549566`, Input Target gid `1846488191`. Varian snapshot gid `190762219` hanya dipakai jika periodenya cocok. Hitung gid `1264049692` untuk verifikasi, bukan realisasi tambahan.

| Nama target | Target (Rp / satuan sumber) | Realisasi Total | W1 | W2 | W3 | W4 | Analisa |
|---|---:|---:|---:|---:|---:|---:|---|
| NAMA TARGET INDUK | ... | ... | ... | ... | ... | ... | Capaian, gap, sumber agregasi, keterangan/kendala |
| -- NAMA CABANG | ... | ... | ... | ... | ... | ... | Progres, kontribusi, keterangan/kendala |
| ---- NAMA SUBCABANG | ... | ... | ... | ... | ... | ... | Progres, kontribusi, keterangan/kendala |

Gunakan aturan hierarki terbaru di atas. W1–Wn merupakan delta; Realisasi Total adalah realisasi periode. Jika hanya ada snapshot tanpa histori, kolom mingguan `BELUM ADA DATA`; jangan memindahkan seluruh snapshot ke minggu tanggal update. Bahas gap dan masalah validasi seperti nama ganda/target kosong. Rekonsiliasi dengan Omset toko tanpa menjumlah kedua tampilan.

## Silmi Gallery Konsinyasi

**Sumber:** gid `1050651405`; header TANGGAL, Customer, Jumlah (PCS), Nominal (Rp).

| Customer / kode | Jumlah W1 (pcs) | W2 | W3 | W4 | Total (pcs) | Nominal W1 (Rp) | W2 | W3 | W4 | Total (Rp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

**Analisis:** kuantitas/nominal mingguan, konsentrasi customer, nilai rata-rata per pcs bila sah, dan rekonsiliasi cabang KONSINYASI. Header tidak membuktikan apakah nominal merupakan titip, laku, tagihan atau pembayaran; nyatakan batasan sampai dikonfirmasi. Jangan mengarang umur piutang/stok sisa. Tampilkan identitas seperlunya, tanpa kontak/informasi sensitif.

# Laporan Emil

## Breakdown Target Mitra

**Sumber:** Data Raw gid `1426427025`, Laporan Target gid `300834592`, Input Target gid `1828223244`. Varian snapshot `BREAKDOWN TARGET COPY` gid `384644731` hanya untuk periode yang cocok. Hitung gid `199422295` dipakai memeriksa hierarki/rekonsiliasi.

| Nama target / mitra berhierarki | Target (Rp / satuan sumber) | Realisasi Total | W1 | W2 | W3 | W4 | Analisa dan keterangan |
|---|---:|---:|---:|---:|---:|---:|---|
| TARGET INDUK | ... | ... | ... | ... | ... | ... | Capaian, gap, sumber agregasi |
| -- KELOMPOK MITRA | ... | ... | ... | ... | ... | ... | Kontribusi dan hambatan |
| ---- MITRA / SUBTARGET | ... | ... | ... | ... | ... | ... | Progres, keterangan, tindak lanjut |

**Analisis:** capaian/gap dan perkembangan tiap cabang, kontribusi mitra, serta kendala/keterangan tertulis. Gunakan awalan `--` sebanyak kedalaman−1. Jangan menjumlah kelompok dan anggotanya. Jika data masih dicocokkan, nyatakan realisasi belum final dan apa yang harus diverifikasi. Snapshot tidak otomatis histori mingguan. Penjualan mitra dapat sudah tercakup Omset Selvi, sehingga tidak ditambahkan lagi sebagai pendapatan baru.

## Poin Booster

**Sumber histori:** gid `861500012` (judul dua spasi sebelum tanda hubung), input Tanggal, Nama Program, Customer, Model Produk, Point. Varian satu spasi gid `2141105441` adalah matriks alternatif; periode dan satuannya harus diperiksa.

### A. Progres mingguan

| Nama program | Customer / kode | Model produk | W1 (poin) | W2 | W3 | W4 | Total (poin) | Analisa |
|---|---|---|---:|---:|---:|---:|---:|---|
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

### B. Rekap periode per customer dan model

| Nama program | Customer / kode | Model 1 (poin) | Model 2 (poin) | Model berikutnya | Total (poin) |
|---|---|---:|---:|---:|---:|
| ... | ... | ... | ... | ... | ... |

Nama model mengikuti master/sumber, bukan dihardcode. Tabel B adalah tampilan lain dari A, bukan tambahan poin.

**Analisis:** kenaikan poin, peserta unik/aktif, konsentrasi customer/model, perubahan poin per catatan vs jumlah peserta, serta gap **jika target poin tersedia**. Label penilaian minimal 30 pcs pada varian lama bukan otomatis rumus konversi poin/reward. Jangan menyamakan poin, pcs, transaksi, omzet atau jumlah distributor. Aturan kelayakan/reward yang belum tersedia ditulis `BELUM ADA DATA`.

## Poin Bulanan

**Sumber histori:** gid `1431987840` (dua spasi sebelum tanda hubung). Varian satu spasi gid `440312520` adalah matriks alternatif, bukan otomatis periode/histori yang sama.

### A. Progres per kategori pembelian

| Customer / kode | Nama program | Kategori pembelian | W1 (poin) | W2 | W3 | W4 | Total (poin) |
|---|---|---|---:|---:|---:|---:|---:|
| ... | ... | Kategori sumber | ... | ... | ... | ... | ... |

### B. Komposisi periode

| Customer / kode | Omset (poin) | Repeat Order (poin) | Penjualan Booster (poin) | Order Web (poin) | Total (poin) | Analisa |
|---|---:|---:|---:|---:|---:|---|
| ... | ... | ... | ... | ... | ... | ... |

**Analisis:** kategori dominan, peserta aktif, keberulangan aktivitas dan data yang dibutuhkan sebelum penilaian reward. OMSET pada tabel ini kategori **poin**, bukan rupiah. Jangan menjumlah peserta/poin bulanan dengan booster sebagai anggota unik atau volume bisnis baru. Makna tanda `-` pada matriks lama harus dikonfirmasi, bukan langsung menjadi nol.

# Laporan Nikmah

## Rincian Hasil per Akun

**Sumber histori:** Copy of RINCIAN HASIL PER AKUN, gid `16192075`, header input baris 4 A:L. **Rekap periode:** gid `465483729`, header baris 1. Rekonsiliasi keduanya jika definisi dan periode cocok.

### A. Target dan omzet bersih

| Akun / toko | Target bulan (Rp) | W1 omzet bersih (Rp) | W2 | W3 | W4 | Total (Rp) | Capaian (%) | Gap (Rp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

Target bulanan berulang dipakai sekali setelah konsistensi diperiksa. Bila target berubah, jelaskan revisi/versinya; jangan dijumlah atau dirata-ratakan tanpa alasan.

### B. Biaya dan rasio per akun

Buat tabel per akun atau pecah halaman menurut akun agar terbaca.

| Metrik | Satuan / definisi | W1 | W2 | W3 | W4 | Total / rasio periode |
|---|---|---:|---:|---:|---:|---:|
| Biaya iklan sebelum PPN | Rp | ... | ... | ... | ... | ... |
| Biaya iklan + PPN | Rp | ... | ... | ... | ... | ... |
| Koin & admin | Rp | ... | ... | ... | ... | ... |
| Komisi affiliate | Rp | ... | ... | ... | ... | ... |
| Total biaya sumber | Rp; verifikasi komponen | ... | ... | ... | ... | ... |
| Omset Shopee Video | Rp; cek overlap | ... | ... | ... | ... | ... |
| ROAS sumber / proxy efisiensi | kali; pembilang/penyebut jelas | ... | ... | ... | ... | ... |
| RASIO sumber | definisi diverifikasi | ... | ... | ... | ... | ... |

**Grafik disarankan:** tren omzet dan biaya, serta rasio per akun pada grafik terpisah.

**Analisis:** capaian/gap, konsentrasi akun, beban biaya, perbandingan minggu lalu dan basis sebelum/sesudah PPN. Bila pembilang seluruh omzet akun, sebut proxy efisiensi, bukan atribusi iklan yang terbukti. Jangan menjumlah iklan sebelum PPN dengan iklan+PPN, menambahkan omzet video dua kali, atau merata-ratakan ROAS kalender yang diisi nol tanpa observasi. RASIO tidak otomatis sama dengan ROAS.

## Performa Toko

**Sumber:** gid `1645327772`. Sumber yang diperiksa berupa snapshot periode, bukan otomatis histori mingguan.

### A. Aktivitas dan posisi akun

| Toko | Periode | Postingan video | Followers awal | Followers akhir | Selisih followers | Etalase akhir | Iklan satuan / grup | Catatan |
|---|---|---:|---:|---:|---:|---:|---|---|
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

Konfirmasi apakah postingan/etalase/iklan merupakan aktivitas periode atau posisi akhir; label mengikuti definisi. Followers akhir tidak dijumlah antarminggu; selisih = akhir−awal bila basis konsisten. Followers antartoko bukan customer unik.

### B. Performa finansial

| Toko | Penjualan iklan sumber (Rp) | Biaya iklan (Rp) | Laba sumber (Rp) | Rasio laba/penjualan (%) | Selisih pesanan iklan (satuan sumber) | Analisa |
|---|---:|---:|---:|---:|---|---|
| ... | ... | ... | ... | ... | ... | ... |

**Analisis:** bedakan output aktivitas dan hasil bisnis. Label LABA BERSIH tidak membuktikan seluruh biaya sudah diaudit. Tabel W1–Wn hanya dibuat bila histori tersedia; jangan membagi snapshot menjadi empat minggu atau menyamakan empat video sampel dengan seluruh postingan toko.

## Leads Landing Page

**Sumber:** gid `579606125`; periode awal/akhir, jumlah, chat terakhir dan closing. Tab analisa hanya pembanding, bukan tambahan leads.

| Metrik | W1 | W2 | W3 | W4 | Total / rasio periode |
|---|---:|---:|---:|---:|---:|
| Leads | ... | ... | ... | ... | ... |
| Closing | ... | ... | ... | ... | ... |
| Closing / leads (%) | ... | ... | ... | ... | Total closing / total leads |

| Minggu | Catatan chat / kendala sumber | Dampak | Tindakan usulan | PIC / tenggat usulan |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

**Analisis:** volume, closing rate dan kualitas follow-up menurut catatan. Leads bukan otomatis orang unik antarminggu; closing dapat berasal dari lead minggu sebelumnya. Jangan mengklaim cohort conversion tanpa ID/tanggal hubungan. Pembanding nol menghasilkan WoW `N/A`. Biaya per lead/closing dan omzet closing hanya dihitung jika biaya/nominal yang cocok tersedia.

## Analisa Produk per Toko dan Pembatalan

**Sumber histori:** penjualan_produk gid `873952326`. **Rekap:** gid `1371747465` atau `870631327`, sesuai platform/toko/periode. Varian rekap dapat berbeda periode.

| Toko / produk | Metrik | Satuan | W1 | W2 | W3 | W4 | Total / rasio periode |
|---|---|---|---:|---:|---:|---:|---:|
| ... | Pembatalan | pcs | ... | ... | ... | ... | ... |
| ... | Penjualan iklan langsung | pcs | ... | ... | ... | ... | ... |
| ... | Penjualan iklan | pcs | ... | ... | ... | ... | ... |
| ... | Penjualan Ecoll | pcs | ... | ... | ... | ... | ... |
| ... | Rasio pembatalan | %; penyebut terverifikasi | ... | ... | ... | ... | Total pembatalan / total volume pembanding |

**Analisis:** kontribusi, tren volume dan pembatalan. Bedakan pcs dari nomor pesanan. Ikuti pembagi rasio yang terverifikasi, bukan memilih kolom karena namanya mirip. Iklan langsung, iklan dan Ecoll dapat beririsan; jangan dijumlah sebagai tiga penjualan berbeda. Pada fixture yang diperiksa ketiganya tampilan metrik yang sama. Alasan batal/checkout ulang harus berasal dari periode yang sama, bukan narasi bulan lain.

## Live — Ringkasan dan Rincian

**Sumber histori:** live_harian gid `517239789`. Alternatif sesuai periode: RINCIAN LIVE gid `1427791897` dan RINGKASAN HASIL LIVE gid `104697132`. Gabungkan kolom komplementer hanya jika tanggal/sesi cocok, bukan menambahkan dua versi transaksi.

### A. Produktivitas dan funnel

| Metrik | Satuan / rumus | W1 | W2 | W3 | W4 | Total / rasio periode |
|---|---|---:|---:|---:|---:|---:|
| Durasi | jam | ... | ... | ... | ... | ... |
| Penonton | hitungan sumber; belum tentu unik | ... | ... | ... | ... | ... |
| View per jam | penonton / jam | ... | ... | ... | ... | Total penonton / total jam |
| Tambah keranjang | hitungan sumber | ... | ... | ... | ... | ... |
| Penonton bertahan | hitungan sumber | ... | ... | ... | ... | ... |
| RA / retensi | bertahan / penonton; cek definisi | ... | ... | ... | ... | ... |
| Transaksi | transaksi | ... | ... | ... | ... | ... |
| CR | transaksi / penonton bertahan jika sesuai sumber | ... | ... | ... | ... | ... |

### B. Biaya dan omzet

| Metrik | W1 (Rp) | W2 | W3 | W4 | Total (Rp) |
|---|---:|---:|---:|---:|---:|
| Biaya iklan | ... | ... | ... | ... | ... |
| Biaya koin | ... | ... | ... | ... | ... |
| Biaya gaji | ... | ... | ... | ... | ... |
| Total biaya sumber | ... | ... | ... | ... | ... |
| Omzet live | ... | ... | ... | ... | ... |

Voucher diklaim ditampilkan terpisah dengan satuan sumber, bukan sebagai rupiah tanpa nilai voucher.

**Analisis:** jangkauan/jam, retensi, transaksi, omzet/jam dan biaya/transaksi. Bedakan CR terhadap penonton bertahan dari CR terhadap semua penonton. Omzet−biaya live bukan otomatis laba bersih karena HPP/biaya lain belum lengkap. Target dalam header harus dikonfirmasi berlaku untuk periode/satuan yang sama; target per hari tidak menjadi target total tanpa jumlah hari observasi. Grafik trafik/konversi dipisahkan skalanya. Omzet live tidak ditambahkan lagi jika sudah tercakup akun.

## Performa Shopee per Toko

**Sumber histori:** shopee_harian gid `1842247725`. Tampilan/alternatif gid `305136770`, `1103548115`, `931846803`. Pilih satu basis sesuai periode; narasi ringkasan bukan pengganti data yang hilang.

### A. Trafik dan konversi

| Toko | Metrik | W1 | W2 | W3 | W4 | Total / rasio periode |
|---|---|---:|---:|---:|---:|---:|
| ... | Pesanan (pesanan) | ... | ... | ... | ... | ... |
| ... | Pengunjung (hitungan sumber) | ... | ... | ... | ... | ... |
| ... | Pesanan / pengunjung (%) | ... | ... | ... | ... | Total pesanan / total pengunjung |

| Toko | Target konversi yang berlaku | Konversi periode | Selisih (poin persentase) | Analisa |
|---|---:|---:|---:|---|
| ... | ... | ... | ... | ... |

**Analisis:** apakah perubahan pesanan diikuti trafik, konversi, atau keduanya secara aritmetis. KONVERSI OMSET pada sumber bisa berarti pesanan/pengunjung, bukan rupiah; tampilkan definisi terverifikasi. Jangan menerapkan target header periode lama ke periode baru. Nol hasil ekspansi kalender bukan bukti aktivitas aktual nol bila input hanya observasi mingguan.

### B. Pesanan, Pembatalan, dan Checkout Ulang

**Sumber:** shopee_rekap gid `1009950355`; kategori, satuan, periode, toko, dari_toko/ke_toko, produk, detail, nilai, catatan.

| Toko | Kategori metrik sumber | Satuan | W1 | W2 | W3 | W4 | Total | Catatan |
|---|---|---|---:|---:|---:|---:|---:|---|
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

| Periode / minggu | Dari toko | Ke toko | Produk / rincian | Jumlah kasus | Interpretasi / batas data |
|---|---|---|---|---:|---|
| ... | ... | ... | ... | ... | ... |

Buat matriks perpindahan/checkout ulang hanya jika kategorinya tersedia pada periode tersebut. Pesanan masuk, batal, checkout ulang dan perpindahan dapat beririsan, bukan komponen permintaan baru untuk dijumlah. Rekonsiliasi nomor pesanan dengan nomor pesanan, bukan pcs pembatalan produk.

## Ringkasan Performa TikTok

**Sumber histori:** tiktok_harian gid `1824464287`; tampilan gid `497408270`. Omzet/iklan akun diambil dari sumber akun yang cocok, bukan disimpulkan dari jumlah transaksi.

| Metrik | Satuan / definisi | W1 | W2 | W3 | W4 | Total / rasio periode |
|---|---|---:|---:|---:|---:|---:|
| Impresi total | impresi | ... | ... | ... | ... | ... |
| Pengunjung | hitungan sumber | ... | ... | ... | ... | ... |
| Transaksi | transaksi | ... | ... | ... | ... | ... |
| CR | transaksi / pengunjung | ... | ... | ... | ... | ... |
| Impresi kartu produk | impresi | ... | ... | ... | ... | ... |
| Impresi affiliate | impresi | ... | ... | ... | ... | ... |
| Impresi video | impresi | ... | ... | ... | ... | ... |
| Klik kartu produk | klik | ... | ... | ... | ... | ... |
| Klik affiliate | klik | ... | ... | ... | ... | ... |
| Klik video | klik | ... | ... | ... | ... | ... |

**Analisis:** jangkauan, kunjungan, transaksi, konversi dan kontribusi jalur. Klik bukan pengunjung unik. Rekonsiliasi impresi total dengan komponen hanya jika dinyatakan saling melengkapi. Target CR dalam header perlu konfirmasi, bukan standar kelulusan permanen. Pisahkan pertumbuhan trafik dari kontribusi laba akun.

## Data Affiliate dan Performa Video

**Sumber:** DATA AFFILIATE gid `1552741197`, tiktok_video gid `1330896963`. Periode/keaktifan dapat berbeda; cocokkan dan deduplikasi video sebelum menggabungkan.

### A. Rincian konten

| Akun / kreator | Produk | Waktu posting | Minggu posting | Tautan | Tayangan teramati | Persentase menonton | Suka | Dibagikan | CTR sumber | Interaksi sumber |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

### B. Ringkasan cohort posting

| Minggu posting | Video unik dalam sampel | Akun unik dalam sampel | Tayangan teramati saat ekstraksi | Suka teramati | Dibagikan teramati | Cakupan |
|---|---:|---:|---:|---:|---:|---|
| ... | ... | ... | ... | ... | ... | ... |

**Analisis:** konten menonjol, umur konten, produk dan hipotesis yang akan diuji. Tayangan/suka umumnya snapshot saat diambil, bukan tambahan pada minggu posting; tulis tanggal ekstraksi dan label cohort. Sampel video bukan seluruh postingan toko/semua kreator. Dedup berdasarkan ID/URL yang sah. Jangan menjumlah/merata-ratakan CTR, watch rate atau interaksi tanpa pembilang/penyebut sesuai. Jika komponen tidak tersedia, rasio gabungan `BELUM ADA DATA`. Jangan mengarang penjualan/komisi dari tayangan; URL dummy bukan tautan konten nyata.

## Analisa Terpadu dan Prioritas Tindakan

**Sumber pembanding:** analisa gid `352619569`; cocokkan periode, kategori, minggu, kanal, detail, nilai, satuan, status target dan catatan dengan sumber detail.

| Kanal / kategori | Metrik | Satuan | W1 | W2 | W3 | W4 | Total / nilai akhir | Analisa singkat |
|---|---|---|---:|---:|---:|---:|---:|---|
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

| Prioritas | Temuan terukur | Kendala / hipotesis | Tindakan usulan | PIC usulan | Tenggat usulan | Ukuran selesai |
|---|---|---|---|---|---|---|
| ... | ... | ... | ... | ... | ... | ... |

Rangkum keputusan tanpa penjumlahan baru metrik yang beririsan. Jika rekap/narasi berbeda dari detail, tampilkan selisih dan status **PERLU REKONSILIASI**. Nilai ads/laba dalam teks boleh dipakai bila definisi/periode jelas dan diberi label menurut sumber, bukan audit keuangan.

# Pemetaan Seluruh Tab dan Pencegahan Duplikasi

Workbook: **TEST LAPORAN SALES**, ID `1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q`. Pemetaan ini mencakup 42 tab, bukan 42 laporan atau transaksi terpisah. Nama persis/tautan ada di [data-sources.md](data-sources.md).

| Bagian format | gid sumber / pendukung | Perlakuan |
|---|---|---|
| Selvi — Omset | `0`, `841156468` | Alternatif sesuai periode/status. |
| Selvi — Program | `27687287`, `1887877984` | Histori dan kendala satu periode. |
| Selvi — Produk Baru | `1117783370`, `488578625` | Satu seri; tiga kelompok nominal. |
| Selvi — Canvassing | `1812358078` | Satu timeline, input/tampilan tidak dihitung ganda. |
| Selvi — Konsinyasi | `1050651405` | Cocokkan cabang toko dan definisi nominal. |
| Selvi — Target Toko | `190762219`, `1846488191`, `1057549566`, `647922216`, `1264049692` | Varian snapshot, Input, Laporan, Raw, Hitung; satu keluarga data. |
| Emil — Target Mitra | `384644731`, `1828223244`, `300834592`, `1426427025`, `199422295` | Varian snapshot, Input, Laporan, Raw, Hitung; tidak ditotal antartab. |
| Emil — Booster | `2141105441`, `861500012` | Matriks alternatif dan histori/master/rekap. |
| Emil — Bulanan | `440312520`, `1431987840` | Matriks alternatif dan histori/master/rekap. |
| Nikmah — Hasil Akun | `465483729`, `16192075` | Rekap dan input/ekspansi rasio; hindari target berulang. |
| Nikmah — Performa Toko | `1645327772` | Snapshot, tidak dipaksakan menjadi histori. |
| Nikmah — Leads | `579606125` | Leads, closing, catatan periode. |
| Nikmah — Produk per Toko | `870631327`, `1371747465`, `873952326` | Dua varian rekap dan histori; cek periode/platform/toko. |
| Nikmah — Live | `104697132`, `1427791897`, `517239789` | Ringkasan, biaya dan histori; bukan tiga aktivitas tambahan. |
| Nikmah — Shopee | `931846803`, `1103548115`, `305136770`, `1842247725`, `1009950355` | Ringkasan, dua rincian, histori dan kategori rekap. |
| Nikmah — TikTok | `497408270`, `1824464287` | Tampilan dan histori, jangan dijumlah. |
| Nikmah — Affiliate / Video | `1552741197`, `1330896963` | Dedup video, bedakan snapshot dan cohort. |
| Nikmah — Analisa | `352619569` | Pembanding/ringkasan, bukan transaksi tambahan. |

## Perlakuan Sheet Pendukung

- **Input Target:** definisi hierarki dan input terakhir, bukan seluruh histori; kolom otomatis tidak ditimpa.
- **Data Raw:** delta bertanggal; saring periode, ID/path dan satuan. Revisi/duplikasi perlu diurai; nama berulang tidak otomatis catatan ganda.
- **Laporan Target:** rekap periode/keterangan; cocokkan hasil raw tanpa mengubah parameter dalam tugas baca-saja.
- **Hitung:** ID, path, level, parent, target terakhir, realisasi langsung dan rollup level 10–1; alat verifikasi, bukan transaksi baru. Pemeriksaan header tidak membuktikan formula/Apps Script telah diaudit.
- **Snapshot/matriks lama:** boleh dipakai untuk periode yang cocok, tetapi tidak dibagi ke minggu tanpa histori.
- **Master referensi:** daftar nama akun/customer/model/kategori, bukan peserta aktif atau aktivitas baru.
- **Copy of / spasi ganda / satu-dua tanda hubung:** pilih berdasarkan gid/judul persis; jangan dinormalisasi atau digabung diam-diam.
- **Validasi bermasalah:** tampilkan nama ganda, target kosong, dan ketidakcocokan periode sebagai risiko kualitas data. Jangan memperbaiki Sheets tanpa permintaan.

# Pemeriksaan Akhir

- [ ] Baca ulang format ini sebelum membuat laporan; generator lama wajib disesuaikan bila bagian/kolom berubah.
- [ ] Semua bagian yang diminta tersedia; data yang belum tersedia dijelaskan, bukan dihilangkan diam-diam.
- [ ] Tanggal minggu, hari parsial, satuan, status data dan sumber jelas.
- [ ] Produk Selvi tetap tiga kelompok nominal, hierarki level 1 tanpa awalan, level 2 `--`, level 3 `----`.
- [ ] Target/snapshot/rasio/kumulatif tidak dijumlah keliru; tidak ada transaksi/omzet dihitung ganda.
- [ ] Total dan persentase dihitung dengan tool/kode; selisih rekonsiliasi diungkapkan.
- [ ] Kendala/hipotesis dipisahkan; data hilang memakai BELUM ADA DATA beserta pihak yang perlu mengisi.
- [ ] Tindak lanjut memuat apa, PIC dan tenggat; usulan tidak diklaim sebagai persetujuan.
- [ ] PDF diperiksa melalui ekstraksi teks dan gambar halaman padat/grafik/akhir, tanpa clipping atau overlap.
- [ ] Hasil di `reports/`, format tetap di `knowledge/`; tidak ada perubahan Sheets tanpa permintaan.
