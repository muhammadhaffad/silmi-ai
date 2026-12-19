# Integrasi profil Hermes — Customer Service

Panduan operator (bukan bagian dari percakapan pelanggan). Gunakan profil terpisah untuk CS, jangan ubah profil marketing-sales atau production-control.

## 1. Workspace

Letakkan folder customer-service dari patch di root workspace silmi-ai/ yang sudah ada. Arahkan working directory sesi CS ke folder tersebut. Pastikan AGENTS.md CS (bukan hanya global AGENTS.md) aktif di sesi privat.

## 2. Merge pengaturan profil CS

Contoh berikut adalah potongan config.yaml milik profil Customer Service yang sedang digunakan. Gabungkan key yang sudah ada; sesuaikan absolute path dan alamat MCP asli. Jangan menimpa config lengkap atau menaruh credentials dalam workspace.

```yaml
terminal:
  cwd: /PATH/SILMI-AI/customer-service

skills:
  external_dirs:
    - /PATH/SILMI-AI/customer-service/skills

mcp_servers:
  silmi_cs:
    url: "https://MCP-INTERNAL-HOST/mcp/silmi-cs"
    tools:
      include:
        - search_modelbarang
        - search_sku_by_model
        - check_stock
        - list_ready_stock_by_model
```

- Jika versi Hermes Anda memuat project skill dengan mekanisme lain, gunakan konfigurasi workspace yang sudah bekerja untuk agent lain. Periksa bahwa skill versi 4.0.0 benar-benar terlihat. Skill bernama sama yang sudah tersimpan pada profil bisa memiliki prioritas lebih tinggi; jangan biarkan versi lama aktif.
- Gunakan hanya MCP CS pada profil publik. Nonaktifkan akses tool internal, shell bebas, file workspace agent lain, egress tidak diperlukan dan penulisan skill/konfigurasi oleh agent pelanggan. Instruksi bukan kontrol akses.
- Endpoint tanpa autentikasi harus dibatasi ke jaringan internal. Jangan mengeksposnya ke internet publik.

## 3. Ganti bagian SOUL lama yang bertentangan

SOUL.md adalah instruksi profil Hermes dan bukan file workspace customer-service. Bila pernah menggabungkan snippet Fase 1 versi lama, ganti hanya bagian stock assistant lama dengan aturan berikut, bukan seluruh SOUL:

> Hanya tangani ketersediaan stok pada Fase 1. Ikuti AGENTS.md dan skill silmi-stock-assistant versi 4.0.0 di workspace customer-service. Cari model dengan nama pendek terlebih dahulu. Jika pelanggan meminta daftar pilihan yang ready, beberapa varian atau warna bebas pada satu model, panggil list_ready_stock_by_model dengan limit 200 dan baca halaman berikutnya hanya jika has_more=true. Langsung jawab dan sebutkan stock_qty per SKU, tanpa search SKU atau check_stock tambahan. Untuk jumlah yang diminta, cocokkan stock_qty; jangan minta konfirmasi CS jika cukup. Jika pelanggan meminta varian spesifik, lanjutkan ke SKU dalam satu model yang sudah teridentifikasi → check_stock. Bila hasil search bertanda needs_confirmation atau needs_sku_confirmation, nilai konteks pelanggan dan semua bukti kandidat terlebih dahulu; lanjutkan hanya jika pilihan unik dan kuat. Jangan memilih karena skor tertinggi, mengarang ID, atau membuka SKU dari model yang belum pasti. Jika bukti belum cukup, tanyakan pembeda dan tunggu jawaban. Jangan mengklaim ready/habis dari stok tidak terverifikasi. Di luar scope, ikuti gate/handover eksternal yang tersedia.

Hapus aturan lama yang melarang menyebut jumlah stok terverifikasi atau menyatakan tool hanya bisa ready/habis; jangan mempertahankan aturan lama yang menyatakan needs_confirmation harus langsung bertanya. Pastikan definisi resolved konsisten: dapat berasal dari pilihan eksplisit pelanggan atau evaluasi bukti yang kuat, bukan selalu konfirmasi manual.

## 4. Uji sebelum aktif

Buka sesi baru agar konteks lama tidak ikut. Pastikan AGENTS.md CS terbaca, skill versi baru terdeteksi, dan empat MCP tool tersedia. Gunakan skenario references/test-scenarios.md. Lakukan pengujian privat, termasuk penanganan intent di luar scope, read/unread, isolasi chat dan takeover pada gateway. Jangan aktifkan nomor publik sampai gate tersebut benar-benar tersedia dan lulus pengujian.
