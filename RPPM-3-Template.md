---
dokumen: template-rppm
versi: 1.0
dibaca_oleh: AI
penanda_isian: "{{nama_isian}}"
penanda_ulang: "<!-- ULANGI: ... -->"
---

<!-- MULAI TEMPLATE -->

# RENCANA PELAKSANAAN PEMBELAJARAN MENDALAM (RPPM)

| | |
|---|---|
| Nama sekolah | {{nama_sekolah}} |
| Nama guru | {{nama_guru}} |
| Tahun ajaran | {{tahun_ajaran}} |
| Mata pelajaran | {{mapel}} |
| Fase / Kelas / Semester | {{fase}} / {{kelas}} / {{semester}} |
| Bab / Topik | {{bab_topik}} |
| Alokasi waktu | {{jumlah_pertemuan}} pertemuan × {{jp_per_pertemuan}} JP × 35 menit |

## A. Identifikasi

### 1. Murid

| Aspek | Uraian |
|---|---|
| Gambaran umum | {{gambaran_umum}} |
| Latar belakang dan pengalaman | {{latar_belakang_murid}} |
| Minat | {{minat_murid}} |
| Kebutuhan khusus | {{kebutuhan_khusus}} |

| Tingkat | Kemampuan yang terlihat | Jumlah | Penyesuaian kegiatan |
|---|---|---|---|
| Tinggi | {{tinggi_kemampuan}} | {{tinggi_jumlah}} | {{tinggi_penyesuaian}} |
| Sedang | {{sedang_kemampuan}} | {{sedang_jumlah}} | {{sedang_penyesuaian}} |
| Rendah | {{rendah_kemampuan}} | {{rendah_jumlah}} | {{rendah_penyesuaian}} |

### 2. Materi dan profil lulusan

| Aspek | Uraian |
|---|---|
| Karakteristik materi | {{karakteristik_materi}} |
| Dimensi profil lulusan | {{dimensi_profil}} |

## B. Desain Pembelajaran

**Capaian Pembelajaran**
Elemen: {{elemen}}
{{cp_elemen}}

**Tujuan Pembelajaran**
{{kode_tp}}: {{tujuan_pembelajaran}}

**Kriteria ketercapaian (KKTP)**
<!-- ULANGI: satu baris untuk setiap KKTP -->
{{kktp_nomor}}. {{kktp_teks}}

Batas ketercapaian: {{batas_ketercapaian}}

**Tujuan per kegiatan**

| No | Tujuan per kegiatan | KKTP | Pertemuan |
|---|---|---|---|
<!-- ULANGI: satu baris untuk setiap tujuan per kegiatan -->
| {{tpk_nomor}} | Melalui {{tpk_kegiatan}}, murid dapat {{tpk_hasil}} dengan {{tpk_ukuran}}. | {{tpk_kktp}} | {{tpk_pertemuan}} |

| Aspek | Uraian |
|---|---|
| Pertanyaan pemantik | {{pertanyaan_pemantik}} |
| Model | {{model}} |
| Metode | {{metode}} |
| Alasan memilih model | {{alasan_model}} |
| Ruang fisik | {{ruang_fisik}} |
| Budaya belajar | {{budaya_belajar}} |
| Lintas disiplin ilmu (opsional) | {{lintas_disiplin}} |
| Kemitraan (opsional) | {{kemitraan}} |
| Pemanfaatan digital (opsional) | {{pemanfaatan_digital}} |
| Media, alat, dan bahan | {{alat_bahan}} |

## C. Pengalaman Belajar

<!-- ULANGI: satu judul dan satu tabel untuk setiap pertemuan -->
### Pertemuan {{pertemuan_nomor}}: {{pertemuan_judul}}

| Tahap | Langkah model | Kegiatan guru dan murid | Prinsip | Menit |
|---|---|---|---|---|
| Pembuka | – | {{pembuka_kegiatan}} | {{pembuka_prinsip}} | {{pembuka_menit}} |
| Memahami | {{memahami_langkah}} | {{memahami_kegiatan}} | {{memahami_prinsip}} | {{memahami_menit}} |
| Mengaplikasi | {{mengaplikasi_langkah}} | {{mengaplikasi_kegiatan}} | {{mengaplikasi_prinsip}} | {{mengaplikasi_menit}} |
| Merefleksi | {{merefleksi_langkah}} | {{merefleksi_kegiatan}} | {{merefleksi_prinsip}} | {{merefleksi_menit}} |
| Penutup | – | {{penutup_kegiatan}} | {{penutup_prinsip}} | {{penutup_menit}} |
| **Jumlah** | | | | **{{total_menit}}** |

## D. Asesmen Pembelajaran

### 1. Asesmen awal (opsional)

| No | Tugas | Kemampuan syarat | Jawaban |
|---|---|---|---|
<!-- ULANGI: 3 baris -->
| {{awal_nomor}} | {{awal_tugas}} | {{awal_kemampuan}} | {{awal_jawaban}} |

| Hasil | Tindak lanjut |
|---|---|
| Benar 3 | {{awal_tindak_tinggi}} |
| Benar 1–2 | {{awal_tindak_sedang}} |
| Benar 0 | {{awal_tindak_rendah}} |

### 2. Asesmen proses dan akhir

| Waktu | Teknik | Instrumen | KKTP |
|---|---|---|---|
<!-- ULANGI: satu baris untuk setiap asesmen -->
| {{asesmen_waktu}} | {{asesmen_teknik}} | {{asesmen_instrumen}} | {{asesmen_kktp}} |

## E. Remedial dan Pengayaan

| Keadaan | Cara | Kegiatan |
|---|---|---|
| 1–5 murid belum mencapai | Bimbingan langsung oleh guru | {{remedial_sedikit}} |
| Lebih dari 5, sampai separuh kelas | Kelompok kecil, dibantu tutor sebaya dan dipantau guru | {{remedial_sedang}} |
| Lebih dari separuh kelas | Ajarkan ulang dengan cara atau media yang berbeda | {{remedial_banyak}} |
| Pengayaan | Memperdalam materi yang sama | {{pengayaan}} |

## F. Refleksi

### 1. Refleksi murid

| Pertanyaan | Jawaban murid |
|---|---|
<!-- ULANGI: 3 baris, kolom jawaban dibiarkan kosong -->
| {{refleksi_murid}} | |

### 2. Refleksi guru (diisi setelah mengajar)

| Hal | Pertanyaan pemandu | Catatan |
|---|---|---|
| Ketercapaian | Berapa murid yang mencapai setiap kriteria? Apa buktinya? | |
| Metode | {{refleksi_metode}} | |
| Media | {{refleksi_media}} | |
| Kendala | {{refleksi_kendala}} | |
| Tindak lanjut | Apa yang diubah pada pertemuan berikutnya? | |

## G. Daftar Pustaka

{{daftar_pustaka}}

## H. Lampiran

{{daftar_lampiran}}

| Mengetahui, Kepala Sekolah | {{tempat_tanggal}}, Guru |
|---|---|
| {{nama_kepala_sekolah}} | {{nama_guru}} |
| NIP {{nip_kepala_sekolah}} | NIP {{nip_guru}} |

<!-- AKHIR TEMPLATE -->

# Kamus Isian

Kolom **Sumber**: SALIN = salin persis dari berkas CP-TP-ATP. GURU = dari formulir. SUSUN = disusun AI. HITUNG = hasil hitungan.

| Isian | Sumber | Diambil dari | Aturan |
|---|---|---|---|
| nama_sekolah, nama_guru, nip_guru, nama_kepala_sekolah, nip_kepala_sekolah, tahun_ajaran, tempat_tanggal | GURU | Formulir D | Tandai jika kosong |
| mapel, fase, kelas, semester | SALIN | Bagian depan berkas dan atribut TP | Harus cocok dengan kode TP |
| bab_topik | GURU | Formulir C | Jika kosong, susun nama topik dari lingkup_materi |
| jumlah_pertemuan, jp_per_pertemuan | GURU | Formulir A | Wajib |
| gambaran_umum | GURU | jumlah_murid | Satu kalimat, tanpa dugaan |
| latar_belakang_murid, minat_murid, kebutuhan_khusus | GURU | Formulir C | Hapus barisnya jika kosong |
| tinggi_kemampuan, tinggi_jumlah, sedang_kemampuan, sedang_jumlah, rendah_kemampuan, rendah_jumlah | GURU | murid_tinggi, murid_sedang, murid_rendah | Tandai jika kosong |
| tinggi_penyesuaian, sedang_penyesuaian, rendah_penyesuaian | SUSUN | Kemampuan setiap tingkat dan TP | Tiga penyesuaian harus berbeda, tujuan tetap sama |
| karakteristik_materi | SUSUN | materi_inti dan lingkup_materi | 2–4 kalimat: inti, bagian sulit, kegunaan |
| dimensi_profil | SALIN | Atribut dimensi_profil | Salin semua, jangan ditambah |
| elemen, cp_elemen | SALIN | Judul ELEMEN dan isi CP-ELEMEN | Salin persis. Nomor halaman boleh dihapus |
| kode_tp, tujuan_pembelajaran | SALIN | Kode dan rumusan | Salin persis |
| kktp_nomor, kktp_teks | SALIN | Daftar kktp | Salin semua, nomori sesuai urutan |
| batas_ketercapaian | GURU | Formulir B | Tandai jika kosong |
| tpk_nomor, tpk_kegiatan, tpk_hasil, tpk_ukuran, tpk_kktp, tpk_pertemuan | SUSUN | KKTP dan jumlah pertemuan | Semua KKTP harus muncul |
| pertanyaan_pemantik | SUSUN | Topik dan pengalaman murid | 2 pertanyaan terbuka |
| model | GURU atau SUSUN | model_pilihan atau tabel model | Pilih satu |
| metode, alasan_model | SUSUN | Model dan kata kerja TP | Alasan satu kalimat |
| ruang_fisik | SUSUN | Kegiatan dan alat | Satu kalimat |
| budaya_belajar | SUSUN | dimensi_profil | Satu kebiasaan untuk setiap dimensi |
| lintas_disiplin, kemitraan, pemanfaatan_digital | GURU | Formulir C | Hapus barisnya jika kosong |
| alat_bahan | GURU | alat_tersedia | Tulis jumlah jika guru memberikannya |
| pertemuan_nomor, pertemuan_judul | SUSUN | Tujuan per kegiatan | Judul paling banyak 7 kata |
| pembuka_kegiatan, memahami_kegiatan, mengaplikasi_kegiatan, merefleksi_kegiatan, penutup_kegiatan | SUSUN | Tujuan per kegiatan | 1–4 butir, pisahkan dengan `<br>` |
| memahami_langkah, mengaplikasi_langkah, merefleksi_langkah | SUSUN | Tabel model | Salin nama langkah dari tabel |
| pembuka_prinsip, memahami_prinsip, mengaplikasi_prinsip, merefleksi_prinsip, penutup_prinsip | SUSUN | Jenis kegiatan | Berkesadaran, Bermakna, atau Menggembirakan |
| pembuka_menit, memahami_menit, mengaplikasi_menit, merefleksi_menit, penutup_menit, total_menit | HITUNG | JP × 35 | Jumlah harus tepat |
| awal_nomor, awal_tugas, awal_kemampuan, awal_jawaban | SUSUN | Kemampuan syarat | 3 tugas singkat |
| awal_tindak_tinggi, awal_tindak_sedang, awal_tindak_rendah | SUSUN | Penyesuaian tiga tingkat | Harus sejalan dengan bagian A |
| asesmen_waktu, asesmen_teknik, asesmen_instrumen, asesmen_kktp | SUSUN | KKTP | Semua KKTP harus dinilai |
| remedial_sedikit, remedial_sedang, remedial_banyak, pengayaan | SUSUN | KKTP | Cara berbeda dari kegiatan utama |
| refleksi_murid | SUSUN | Kegiatan | 3 pertanyaan sesuai usia murid |
| refleksi_metode, refleksi_media, refleksi_kendala | SUSUN | Kegiatan dan alat | Satu pertanyaan khusus untuk topik ini |
| daftar_pustaka | GURU | buku | Tandai jika kosong |
| daftar_lampiran | SUSUN | Asesmen dan kegiatan | Tulis hanya yang dipakai: Bahan Ajar, LKM, Rubrik, Soal |
