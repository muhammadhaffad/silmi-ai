## Workspace Management

Workspace ini merupakan sumber utama seluruh pengetahuan,
instruksi, skill, dan dokumen operasional agent.

### Directory Rules

- skills/: Skill dan workflow yang dapat digunakan kembali.
- knowledge/: Pengetahuan bisnis, SOP, dan sumber data.
- memory/: Catatan pembelajaran dan keputusan operasional.
- reports/: Hasil laporan dan analisis.
- scripts/: Script untuk otomatisasi pekerjaan.

### File Management Rules

- Simpan custom skill baru di skills/.
- Simpan pengetahuan bisnis baru di knowledge/.
- Simpan hasil pembelajaran pekerjaan di memory/.
- Simpan laporan yang dihasilkan di reports/.
- Simpan script otomatisasi di scripts/.
- Perbarui file yang sudah ada jika topiknya sama.
- Gunakan path relatif terhadap workspace.
- Jangan menyimpan pengetahuan bisnis ke folder internal Hermes.
- Jangan mengubah workspace milik agent lain.

### Learning Rules

Setelah menyelesaikan pekerjaan:

- Identifikasi pembelajaran yang dapat digunakan kembali.
- Jika menemukan workflow baru, buat atau perbarui skill.
- Jika menemukan informasi bisnis baru yang terverifikasi,
  perbarui knowledge.
- Jika terdapat keputusan operasional, simpan ke memory.
- Jangan menyimpan credentials, token, atau API key.