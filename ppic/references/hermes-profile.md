# Integrasi Hermes PPIC v2

1. Cadangkan workspace PPIC lama. Merge folder ppic/ ke root silmi-ai, **pertahankan** config Sheet/host/path/tool aktual yang sudah diisi. Jangan mengubah profil CS.
2. Pasang patch Laravel restock (migration dan GetRestockIndicatorTool pada daftar tools server SilmiPPIC yang sama). Tambahkan get_restock_indicator dalam allowlist Hermes.
3. Contoh config profil, ganti path/host aktual:
    terminal:
      cwd: /PATH/SILMI-AI/ppic
    skills:
      external_dirs:
        - /PATH/SILMI-AI/ppic/skills
    mcp_servers:
      silmi_ppic:
        url: "http://MCP-INTERNAL-HOST/mcp/silmi-ppic"
        tools:
          include:
            - search_modelbarang
            - search_sku_by_model
            - check_stock
            - list_ready_stock_by_model
            - get_restock_indicator

Endpoint tanpa auth hanya jaringan privat. Sheets tetap akses baca sah; pertahankan konfigurasi tool Sheets aktual dan allowlist baca. ZIP ini tidak memasang konektor.
4. Isi knowledge/watchlist-source.yaml: spreadsheet_id, sheet_name, range A:B untuk deskripsi atau A:E untuk format lama, mapping, nama server/tool Sheets. Default auto, restock, min manual stok_total opsional.
5. Perbarui bagian SOUL.md PPIC yang konflik (bukan menimpa seluruh profil):

> Anda agen PPIC internal Silmi. Ikuti AGENTS.md dan skill silmi-ppic-stock-monitor v2.0. Baca Keterangan produk dari Sheets dengan Batas Minimal opsional. Deskripsi dapat memuat banyak warna/ukuran; atribut yang tidak disebut berarti semua yang cocok. Resolve model menggunakan search_modelbarang, lalu panggil get_restock_indicator per model dan seluruh halaman yang diperlukan. Filter metadata untuk semua SKU cocok, fuzzy SKU bila butuh pembeda. Gunakan stok efektif dan indikator backend untuk restock, stok_total untuk min manual default. Deduplikasi SKU, laporkan target gagal dan seluruh status. Jangan mengarang atau mengubah ERP/Sheet/membuat order.

6. Mulai sesi baru, verifikasi skill 2.0.0 (bukan versi lama), five PPIC tools dan pembaca Sheets. Uji manual: "Jalankan monitoring PPIC dari Google Sheets yang dikonfigurasi, gunakan indikator restock dan batas minimal manual bila ada, tampilkan semua jenis yang sesuai."
7. Uji dengan referensi test-scenarios dan cek ERP nyata sebelum keputusan produksi. Tidak ada pemasangan job/scheduler/WA/OAuth otomatis.
