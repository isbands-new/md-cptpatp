---
dokumen: daftar-isian-word-rppm
versi: 1.0
tanggal: 2026-12-26
pasangan: 06_RPPM_Template_Bertanda.docx
dibaca_oleh: guru, AI, aplikasi
---

# Daftar Isian Template Word RPPM

Berkas ini menjelaskan semua tanda di `06_RPPM_Template_Bertanda.docx`. Jika berbeda dengan RPPM-2 atau RPPM-3, untuk hasil Word **berkas ini yang dipakai**.

## 1. Cara membaca tanda

| Tanda di Word | Arti | Contoh |
|---|---|---|
| `{{nama}}` (kuning) | Diganti dengan isi | `{{nama_guru}}` menjadi nama guru |
| `{{#nama}}` ... `{{/nama}}` (merah kecil) | Bagian di antaranya diulang sebanyak datanya. Jika datanya kosong, bagian itu hilang | 5 KKTP menjadi 5 baris |
| `{{nomor}}` | Nomor urut otomatis di dalam bagian berulang | 1, 2, 3 |
| ☐ | Dicentang aplikasi lewat nama tersembunyi (bagian 6) | ☒ Kreativitas |

**Jangan mengubah tulisan di dalam kurung kurawal.** Huruf, warna, lebar kolom, dan judul boleh diubah.

Label **Sumber**: SALIN = dari data CP-TP-ATP. GURU = dari formulir atau akun. SUSUN = ditulis AI. HITUNG = dihitung aplikasi.

## 2. Isian tunggal

| Tanda | Sumber | Aturan | Jika kosong |
|---|---|---|---|
| nama_sekolah, nama_guru | GURU (akun) | Dari data akun | Tandai kuning |
| nip_guru, nama_kepala_sekolah, nip_kepala_sekolah, tahun_ajaran, tempat_tanggal | GURU | Disimpan di perangkat | Tandai kuning |
| mapel, fase, kelas | SALIN | Harus cocok dengan kode TP | Tidak boleh kosong |
| semester | SALIN | `1 (Ganjil)` atau `2 (Genap)` | Tidak boleh kosong |
| bab_topik | GURU | Boleh disusun AI dari lingkup_materi | AI menyusun |
| jumlah_pertemuan, jp_per_pertemuan | GURU | Angka | Berhenti, minta guru mengisi |
| gambaran_umum | GURU | Satu kalimat dari jumlah murid | Tandai kuning |
| latar_belakang_murid, minat_murid, kebutuhan_khusus | GURU | Tanpa nama dan diagnosis | **Barisnya hilang** |
| tinggi_kemampuan, tinggi_jumlah, sedang_kemampuan, sedang_jumlah, rendah_kemampuan, rendah_jumlah | GURU | Salin dari formulir | Tandai kuning |
| tinggi_penyesuaian, sedang_penyesuaian, rendah_penyesuaian | SUSUN | Tiga cara berbeda, tujuan sama | Wajib diisi AI |
| karakteristik_materi | SUSUN | 2–4 kalimat: inti, bagian sulit, kegunaan | Wajib diisi AI |
| kode_tp, tujuan_pembelajaran | SALIN | Persis | Tidak boleh kosong |
| batas_ketercapaian | GURU | Contoh: minimal 3 dari 4 kriteria | Tandai kuning |
| model | GURU atau SUSUN | Satu dari enam pilihan di bagian 5 | AI memilih |
| metode, alasan_model, ruang_fisik | SUSUN | Alasan satu kalimat | Wajib diisi AI |
| ruang_virtual | GURU | Aplikasi atau grup kelas | **Barisnya hilang** |
| lintas_disiplin, kemitraan | GURU | Satu kalimat | **Barisnya hilang** |
| pemanfaatan_digital | GURU | Alat dan kegunaannya | **Barisnya hilang** |
| digital_cadangan | SUSUN | Cara lain tanpa internet. Hanya jika pemanfaatan_digital terisi | Ikut hilang |
| alat_bahan | GURU | Beserta jumlah jika ada | Tandai kuning |
| awal_tindak_tinggi, awal_tindak_sedang, awal_tindak_rendah | SUSUN | Sejalan dengan penyesuaian tiga tingkat | Wajib diisi AI |
| remedial_sedikit, remedial_sedang, remedial_banyak, pengayaan | SUSUN | Cara berbeda dari kegiatan utama | Wajib diisi AI |

"Tandai kuning" berarti ditulis `[PERLU DIISI GURU: nama data]`.

## 3. Isian berulang

| Bagian | Diulang untuk | Tanda di dalamnya | Sumber | Aturan |
|---|---|---|---|---|
| cp | Setiap elemen CP | elemen, cp_kutipan | SALIN | Ambil dari `cp_kutipan` pada JSON. Biasanya 1, TP lintas elemen 2 atau lebih |
| kktp | Setiap KKTP | kktp_teks | SALIN | Semua, persis, berurutan |
| tujuan_per_kegiatan | Setiap tujuan | tpk_kegiatan, tpk_hasil, tpk_ukuran, tpk_kktp, tpk_pertemuan | SUSUN | Semua KKTP harus muncul |
| pertanyaan_pemantik | 2 pertanyaan | pertanyaan | SUSUN | Pertanyaan terbuka |
| budaya_belajar | Setiap dimensi profil | dimensi (SALIN), kebiasaan (SUSUN) | SALIN dan SUSUN | Satu kebiasaan untuk setiap dimensi |
| pertemuan | Setiap pertemuan | Lihat bagian 4 | SUSUN | Banyaknya sama dengan jumlah_pertemuan |
| asesmen_awal | 3 tugas | awal_tugas, awal_kemampuan, awal_jawaban | SUSUN | Menanyakan kemampuan syarat |
| asesmen | Setiap asesmen | asesmen_waktu, asesmen_teknik, asesmen_instrumen, asesmen_kktp, asesmen_lampiran | SUSUN | Semua KKTP harus dinilai |
| refleksi | 3 pertanyaan | refleksi_murid | SUSUN | Sesuai kegiatan dan usia. Kolom jawaban tetap kosong |
| daftar_pustaka | Setiap buku atau sumber | sumber | GURU | Jika kosong, satu baris bertanda kuning |

## 4. Isi setiap pertemuan

| Tanda | Sumber | Aturan |
|---|---|---|
| pertemuan_nomor | HITUNG | 1, 2, 3 |
| pertemuan_judul | SUSUN | Paling banyak 7 kata |
| pembuka_kegiatan, memahami_kegiatan, mengaplikasi_kegiatan, merefleksi_kegiatan, penutup_kegiatan | SUSUN | Bagian berulang berisi `kegiatan`, 1–4 butir. Jangan menulis nomor, karena nomornya otomatis |
| memahami_langkah, mengaplikasi_langkah, merefleksi_langkah | SALIN | Dari tabel model di RPPM-2, satu langkah satu baris |
| pembuka_prinsip, memahami_prinsip, mengaplikasi_prinsip, merefleksi_prinsip, penutup_prinsip | SUSUN | Satu dari tiga pilihan di bagian 5. Ketiganya muncul dalam satu RPPM |
| pembuka_menit, memahami_menit, mengaplikasi_menit, merefleksi_menit, penutup_menit, total_menit | HITUNG | total_menit = JP × 35 dan sama dengan jumlah lima tahap |

## 5. Pilihan yang boleh dipakai

Isinya harus sama persis, karena di Word berupa daftar pilihan.

| Tanda | Pilihan |
|---|---|
| model | Berbasis masalah, Berbasis projek, Inkuiri, Berbasis permainan, Kontekstual, Kolaboratif |
| ..._prinsip | Berkesadaran, Bermakna, Menggembirakan |
| asesmen_teknik | Observasi, Tes tertulis, Tes lisan, Kinerja, Produk, Portofolio, Penilaian diri |

## 6. Kotak centang

| Nama tersembunyi | Dicentang jika |
|---|---|
| dimensi_keimanan_dan_ketakwaan_terhadap_tuhan_yme, dimensi_kewargaan, dimensi_penalaran_kritis, dimensi_kreativitas, dimensi_kolaborasi, dimensi_kemandirian, dimensi_kesehatan, dimensi_komunikasi | Dimensi itu ada di data TP |
| lampiran_07, lampiran_08, lampiran_09, lampiran_10 | Lampiran itu dipakai di RPPM. Artinya **direncanakan**, belum tentu sudah dibuat |

## 7. Yang selalu dibiarkan kosong

Jawaban murid dan catatan refleksi guru. Keduanya diisi guru setelah mengajar.

## 8. Setelah template terisi

1. Warna kuning dihapus, kecuali pada tulisan `[PERLU DIISI GURU: ...]`.
2. Tidak boleh ada tanda `{{` yang tersisa.
3. Jumlah menit, KKTP, dan dimensi diperiksa aplikasi sebelum berkas bisa diunduh.

## 9. Tambahan pada data JSON

| Nama | Tempat | Isi |
|---|---|---|
| kompetensi | Setiap TP | Kemampuan yang dilatih |
| frasa_cp | Setiap TP | Nomor frasa CP, misalnya `E8.1` |
| cp_kutipan | Setiap TP | Potongan kalimat CP yang persis sama dengan sumber, lengkap dengan nama elemennya |
| frasa | Setiap elemen CP | Isi setiap nomor frasa dari tabel ANALISIS CP |

Untuk RPPM pakai `cp_kutipan`, bukan `frasa`. Sebanyak 21 frasa Pendidikan Pancasila di tabel analisis sudah diringkas, jadi bukan kutipan persis.
