# Peta struktur yang telah dibaca

Sumber: workbook TEST LAPORAN SALES, ID `1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q`. Metadata seluruh 42 tab tersedia di `knowledge/laporan-marketing-struktur.json` relatif workspace. Daftar di bawah mencakup 22 tab dengan pembacaan header/sampel, bukan klaim audit penuh. Baca ulang header terbaru sebelum memproses.

## Selvi
| gid | Tab/fungsi | Header teramati |
|---|---|---|
| 0 | (LAPORAN SELVI) - OMSET | Baris 2 A:J: tanggal, channel, target, pencapaian, target ecer, pencapaian ecer, selisih, selisih ecer, TARGET GP, PENCAPAIAN GP. L:Q blok TARGET OMSET: Periode Mulai, Periode Akhir, Channel, Target, Target Ecer, Target GP. |
| 27687287 | (LAPORAN SELVI) - PROGRAM | Baris 2 A:K: Tanggal, Nama Program, Jenis Target, Target Minimal, Target Maksimal, Pencapaian, Selisih Minimal, Selisih Maksimal, Jenis Program, Status, Kendala. |
| 1117783370 | (LAPORAN SELVI) - PENJUALAN MODEL BARU | Baris 2 A:J: Tanggal, PRODUK, MITRA (PCS), MITRA KEEP, MITRA KIRIM, ONLINE (PCS), ONLINE (OMSET), OFFLINE / TOKO (PCS), OFFLINE / TOKO (OMSET), TOTAL OMSET. Satuan MITRA KEEP/KIRIM perlu dikonfirmasi, jangan menebak dari nama. |
| 1812358078 | (LAPORAN SELVI) - TK SILMI GALLERY CANVASING | Baris 3 A:D input dan H:K tampilan: Tanggal, Tahapan, Keterangan, Hasil Tahapan. Sampel berlabel sintetis; dua blok tidak dijumlah bersama. |
| 1050651405 | (LAPORAN SELVI) - TK SILMI GALLERY KONSINYASI | Baris 2 A:D: TANGGAL, Customer, Jumlah (PCS), Nominal (Rp). Sampel sintetis. |
| 1846488191 | Input Target - (LAPORAN SELVI) -- TOKO BREAKDOWN TARGET | Header baris 5 A:U; lihat aturan target di SKILL.md. |
| 1057549566 | Laporan Target - (LAPORAN SELVI) -- TOKO BREAKDOWN TARGET | Header baris 5 A:M; parameter periode di baris 3. |
| 647922216 | Data Raw - (LAPORAN SELVI) -- TOKO BREAKDOWN TARGET | Header baris 1 A:G; lihat aturan target. |

## Emil
| gid | Tab/fungsi | Header teramati |
|---|---|---|
| 1828223244 | Input Target - (LAPORAN EMIL) - BREAKDOWN TARGET | Struktur A:U sama keluarga Input Target Selvi; header baris 5. |
| 300834592 | Laporan Target - (LAPORAN EMIL) - BREAKDOWN TARGET | Struktur A:M sama keluarga Laporan Target Selvi; header baris 5. |
| 1426427025 | Data Raw - (LAPORAN EMIL) - BREAKDOWN TARGET | Header baris 1 A:G sama keluarga Data Raw Selvi. |
| 861500012 | (LAPORAN EMIL)  - POIN BOOSTER | Dua spasi sebelum tanda hubung. Header baris 3: A:E input Tanggal, Nama Program, Customer, Model Produk, Point; H:J master Customer, Model Produk, Nama Program; L:R laporan program/customer/model/TOTAL. Periode di M1 dan O1 pada sampel. |
| 1431987840 | (LAPORAN EMIL)  - POIN BULANAN | Dua spasi sebelum tanda hubung. Header baris 3: A:E Tanggal, Nama Program, Customer, Kategori Pembelian, Point; H:J master; M:S laporan NAMA PROGRAM, CUSTOMER, OMSET, REPEAT ORDER, PENJUALAN BOOSTER, ORDER WEB, TOTAL. Periode di N1 dan P1 pada sampel. |

Varian satu spasi POIN BOOSTER gid 2141105441 dan POIN BULANAN gid 440312520 hanya terinventarisasi, tidak diasumsikan identik.

## Nikmah
| gid | Tab/fungsi | Header teramati |
|---|---|---|
| 465483729 | (LAPORAN NIKMAH) - RINCIAN HASIL PER AKUN | Baris 1 A:S: TANGGAL AWAL, TANGGAL AKHIR, AKUN, TARGET, OMSET BERSIH, KURANG, BIAYA IKLAN, BIAYA IKLAN + PPN, KOIN & ADMIN, KOMISI AFFILIATE, TOTAL, OMSET SHOPEE VIDEO, ROAS, RASIO, RASIO MINGGU KEMARIN, ANALISIS, ROAS (1 BULAN TERAKHIR), ROAS MINGGU LALU, ANALISIS. V master AKUN TOKO. |
| 579606125 | (LAPORAN NIKMAH) - LEADS LANDING PAGE | Header baris 2 A:E: PERIODE AWAL, PERIODE AKHIR, JUMLAH, CHAT TERAKHIR, CLOSING. |
| 873952326 | (LAPORAN NIKMAH) penjualan_produk | Header baris 1 A:I: tanggal, platform, toko, produk, pembatalan_pcs, penjualan_iklan_langsung_pcs, penjualan_iklan_pcs, penjualan_ecoll_pcs, rasio_pembatalan. |
| 1842247725 | (LAPORAN NIKMAH) shopee_harian | Header baris 1 A:G: tanggal, minggu_ke, toko, jumlah_pesanan, total_pengunjung, konversi_omset_tercatat, pesanan_per_pengunjung. Sampel F bukan nilai omzet rupiah. |
| 517239789 | (LAPORAN NIKMAH) live_harian | Header baris 1 A:P: tanggal, minggu_ke, durasi_jam, penonton, tambah_keranjang, penonton_bertahan, transaksi, biaya_iklan, biaya_koin, biaya_gaji, total_biaya, voucher_diklaim, omzet, view_per_jam, ra_bertahan, cr_conversion. |
| 1824464287 | (LAPORAN NIKMAH) tiktok_harian | Header baris 1 A:L: tanggal, minggu_ke, impresi_produk_total, pengunjung, transaksi, impresi_kartu_produk, impresi_affiliasi, impresi_video, klik_kartu_produk, klik_affiliasi, klik_video, cr_conversion. |
| 1330896963 | (LAPORAN NIKMAH) tiktok_video | Header baris 1 A:J: akun, url, produk, waktu_posting, tayangan_video, persentase_menonton, suka, dibagikan, ctr, interaksi. |
| 1009950355 | (LAPORAN NIKMAH) shopee_rekap | Header baris 1 A:K: periode_mulai, periode_akhir, kategori, toko, dari_toko, ke_toko, produk, detail, nilai, satuan, catatan. Nilai dijumlah hanya untuk kategori/satuan/granularitas yang sebanding. |
| 352619569 | (LAPORAN NIKMAH) analisa | Header baris 1 A:J: periode_mulai, periode_akhir, kategori, minggu_ke, kanal, detail, nilai, satuan, status_target, catatan. |

Tab Nikmah tampilan ringkasan/performa/affiliate dan salinannya yang tidak tercantum di tabel hanya dipetakan melalui metadata. Jangan mengarang kolomnya. Banyak tab di atas memuat catatan DUMMY di kolom samping header: catatan bukan kolom metrik.
