# PRD: Fluteorg

Versi dokumen: 0.6
Status: Draft, menunggu persetujuan pemilik
Lisensi dasar: MIT (turunan dari LuteOrg/lute-v3)
Dibaca bersama: `CLAUDE.md` (cara membangun) dan `docs/ROADMAP.md` (urutan dan versi)

---

## 1. Ringkasan

Fluteorg adalah aplikasi desktop Windows (10 dan 11) untuk belajar bahasa asing dengan cara membaca. Pengguna memasukkan teks, mengklik kata, melihat artinya dari **kamus lokal**, dan menandai status hafalannya. Mesinnya adalah Lute v3 (Python, Flask, SQLite).

Dua aturan paling penting:

> 1. Pengguna cukup menjalankan installer, lalu aplikasi langsung terbuka. Tanpa terminal, Python, file konfigurasi, atau setup manual.
> 2. Aplikasi bekerja sepenuhnya offline. Database, kamus, font, ikon, dan semua pemrosesan ada di komputer pengguna.

## 2. Masalah

- Memasang Lute v3 butuh langkah teknis dan dibuka lewat browser.
- Kamus di Lute umumnya berupa situs web, sehingga arti kata tidak tersedia tanpa internet.

## 3. Tujuan

1. Mulai membaca dalam waktu kurang dari 3 menit setelah installer diunduh.
2. Semua fitur berjalan tanpa internet, termasuk saat instalasi pertama.
3. Semua data tersimpan di komputer pengguna.

Bukan tujuan: menggantikan Lute v3 upstream, atau membangun layanan cloud, akun, dan sinkronisasi.

## 4. Target pengguna

| Persona | Kebutuhan utama |
|---|---|
| Pelajar mandiri | Mulai cepat, progres terlihat |
| Pembaca serius | Teks panjang, kamus cepat, nyaman dibaca |
| Pengajar | Input teks mudah, menyimpan daftar kata |

Asumsi: pengguna tidak paham teknologi.

## 5. Ruang lingkup

### 5.1 Termasuk (1.0)
- Installer Windows
- Jendela desktop biasa
- Tambah teks (tempel atau berkas lokal), lihat, hapus
- Reader dengan kata yang bisa diklik, panel kata, status, catatan
- Kamus bawaan Inggris → Inggris dan Inggris → Indonesia, serta impor kamus sendiri; dipilih saat instalasi dan bisa diubah kapan saja
- Kosakata, Beranda, Statistik, Pengaturan
- Cadangkan dan pulihkan
- Antarmuka Bahasa Indonesia dan Inggris, mode terang dan gelap

### 5.2 Setelah 1.0
- Bahasa dan paket kamus tambahan (1.1)

### 5.3 Tidak termasuk
- Login, akun, langganan, pembayaran
- Sinkronisasi dan cloud
- Fitur yang butuh internet: kamus web, pencarian gambar, impor dari URL, pengecekan pembaruan otomatis maupun manual
- macOS, Linux, aplikasi mobile
- Multi-pengguna
- Streak, liga, leaderboard

Pembaruan dilakukan dengan menjalankan installer versi baru. Data pengguna tetap.

## 6. Persyaratan fungsional

### 6.1 Instalasi dan peluncuran

| ID | Persyaratan |
|---|---|
| F-INS-01 | Installer `.exe` untuk Windows 10 dan 11 |
| F-INS-02 | Tidak meminta pemasangan Python, Node, atau dependensi lain, dan tidak mengunduh apa pun saat instalasi |
| F-INS-03 | Bisa dibuka dari menu aplikasi biasa |
| F-INS-04 | Jendela langsung tampil, tanpa wizard wajib |
| F-INS-05 | Database dan migrasi dijalankan otomatis |
| F-INS-06 | Server internal di `127.0.0.1` dengan port acak |
| F-INS-07 | Satu instance; peluncuran kedua memfokuskan jendela yang ada |
| F-INS-08 | Uninstall tidak menghapus data pengguna kecuali dipilih |
| F-INS-09 | Installer menampilkan halaman pilihan kamus: **Kamus bawaan** (terpilih otomatis) atau **Kamus saya sendiri** |
| F-INS-10 | Jika memilih kamus sendiri, pengguna memilih berkas TSV atau StarDict (`.ifo` beserta berkas pendampingnya). Impor dijalankan aplikasi saat pertama dibuka, dengan indikator progres |
| F-INS-11 | Jika impor gagal, aplikasi tetap terbuka, memakai kamus bawaan, dan menjelaskan alasannya |
| F-INS-12 | Instalasi senyap memakai kamus bawaan. Upgrade tidak menampilkan halaman ini lagi dan tidak mengubah pilihan pengguna |

### 6.2 Offline

| ID | Persyaratan |
|---|---|
| F-OFF-01 | Tidak ada koneksi keluar dalam kondisi apa pun |
| F-OFF-02 | Semua aset halaman berasal dari aplikasi (diperkuat dengan Content-Security-Policy) |
| F-OFF-03 | Fitur Lute yang membutuhkan internet disembunyikan dan diblokir |
| F-OFF-04 | Installer menyertakan komponen tampilan (WebView2) secara offline |

### 6.3 Data

| ID | Persyaratan |
|---|---|
| F-DAT-01 | Data di folder standar OS (bagian 9) |
| F-DAT-02 | Semua data pengguna dalam SQLite dan berkas lokal |
| F-DAT-03 | Pengaturan default tertanam |
| F-DAT-04 | Ekspor menghasilkan satu berkas cadangan; impor membaca berkas yang sama |
| F-DAT-05 | Cadangan otomatis dibuat sebelum migrasi database dan sebelum pemulihan |

### 6.4 Membaca dan belajar

| ID | Persyaratan |
|---|---|
| F-READ-01 | Tempel teks atau buka berkas lokal (`.txt`; format lain mengikuti dukungan Lute) |
| F-READ-02 | Setiap kata bisa diklik dan ditandai sesuai status |
| F-READ-03 | Panel kata menampilkan arti, status, dan catatan |
| F-READ-04 | Perubahan status langsung tersimpan |
| F-READ-05 | Seluruh teks bisa ditandai sudah dibaca |

### 6.5 Kamus lokal

| ID | Persyaratan |
|---|---|
| F-DICT-01 | Kamus bawaan selalu ikut terpasang. Jika pengguna memilih kamus sendiri, kamus bawaan dinonaktifkan dan bisa diaktifkan lagi dari Pengaturan |
| F-DICT-02 | Pengguna bisa menambah atau mengubah arti; arti pengguna diutamakan |
| F-DICT-03 | Pencarian menangani huruf besar/kecil dan bentuk turunan ke bentuk dasar |
| F-DICT-04 | Pengguna bisa mengimpor kamus TSV atau StarDict dari GUI |
| F-DICT-05 | Kamus bisa diaktifkan, diurutkan, dan dihapus |
| F-DICT-06 | Jika kata tidak ditemukan, panel menawarkan isi arti sendiri |
| F-DICT-07 | Sumber dan lisensi setiap kamus ditampilkan di layar Tentang |

Sumber kandidat: data Wiktionary hasil ekstraksi (kaikki.org / Wiktextract), berlisensi CC BY-SA dan GFDL, sehingga wajib atribusi dan data turunannya tetap memakai lisensi tersebut. Kelengkapan arti bahasa Indonesia **belum diukur**; keputusan final ada di ADR 0006.

### 6.6 Dashboard dan pengaturan

| ID | Persyaratan |
|---|---|
| F-DASH-01 | Jumlah kata per status |
| F-DASH-02 | Teks terakhir dibaca |
| F-DASH-03 | Statistik harian sederhana |
| F-SET-01 | Pengaturan diubah dari dalam aplikasi |
| F-SET-02 | Tidak pernah perlu mengedit berkas |

## 7. Persyaratan non-fungsional

| Kategori | Target |
|---|---|
| Peluncuran | Jendela muncul dalam 5 detik pada laptop 8 GB RAM, SSD |
| Pencarian kamus | Di bawah 100 ms |
| Ukuran installer | Di bawah 300 MB termasuk kamus (perlu diukur) |
| Privasi | Tidak ada data yang keluar dari komputer |
| Keamanan | Hanya menerima koneksi `127.0.0.1` |
| Keandalan | Transaksi SQLite; data tidak hilang jika ditutup paksa |
| Aksesibilitas | Aksi utama bisa lewat keyboard; kontras WCAG AA |
| Lokalisasi | Indonesia dan Inggris |
| Log | Lokal, dirotasi, bisa dibuka dari bagian Bantuan di Pengaturan |

## 8. Desain

**Referensi:** ChatGPT, dipakai sebagai arah gaya. Jangan memakai logo, teks, atau asetnya. Jika `docs/DESIGN.md` bertentangan dengan bagian ini, bagian ini yang berlaku.

**Ikon aplikasi:** seruling putih di atas kotak membulat bergradasi hijau.

**Library (gratis, semuanya tertanam di aplikasi):**

| Kebutuhan | Pilihan | Lisensi |
|---|---|---|
| Styling | Tailwind CSS v4 (CLI mandiri, tanpa Node.js) | MIT |
| Komponen UI | daisyUI v5 | MIT |
| Ikon | Lucide | ISC |

CSS dikompilasi saat build, bukan saat aplikasi berjalan. Tema daisyUI disesuaikan dengan token di bawah. Detail di `docs/adr/0004-tailwind-daisyui-lucide.md`.

**Prinsip:**
- Antarmuka netral. Hierarki dibentuk oleh tebal huruf dan jarak.
- Pemisah berupa garis 1px, tanpa bayangan.
- Font sistem untuk UI; Literata (tertanam) untuk teks bacaan.
- Radius 10px; jarak 6/10/16/24px; teks UI maksimal 24px.
- Sidebar 260px, kolom bacaan 720 sampai 768px.
- Antarmuka akromatik mengikuti `docs/DESIGN.md`: aksi utama memakai warna teks, dan sidebar tanpa logo.
- Warna hanya untuk: ikon aplikasi (hijau), status kata, dan pesan error/peringatan. Status kata berwarna adalah penyimpangan sengaja dari referensi karena status adalah informasi.

| Token | Terang | Gelap |
|---|---|---|
| Kanvas | `#ffffff` | `#212121` |
| Sidebar | `#f9f9f9` | `#171717` |
| Teks utama | `#0d0d0d` | `#ececec` |
| Teks sekunder | `#5d5d5d` | `#b4b4b4` |
| Garis | `#0000001a` | `#ffffff1a` |
| Hover | `#0000000d` | `#ffffff0d` |

`#8f8f8f` pada referensi tidak dipakai untuk teks yang harus dibaca karena kontrasnya di atas putih hanya sekitar 3,2:1. Nilai mode gelap adalah usulan kita (referensi hanya mode terang). Gradasi ikon: `#259662` → `#155f4b` → `#072e36`.

Status kata selalu punya warna **dan** ikon atau label.

## 9. Lokasi data

Data pengguna disimpan di `%APPDATA%\Fluteorg\`.

Isi: `lute.db`, `dictionaries.db` (kamus impor), `config.json`, `logs/`, `backups/`. Kamus bawaan berada di folder program dan hanya dibaca.

## 10. Alur utama

1. Jalankan installer, pilih kamus (atau langsung lanjut untuk kamus bawaan), buka aplikasi.
2. Beranda kosong menawarkan "Tambah teks" dan teks contoh.
3. Tempel teks, buka, klik kata.
4. Lihat arti dari kamus lokal, ubah status.
5. Kembali ke Beranda, progres terlihat.

## 11. Arsitektur

- `lute/`: inti (parsing, term, status). Diubah seminimal mungkin.
- `desktop/`: jendela pywebview, server waitress, UI baru, pemblokiran fitur online, layanan kamus.
- Data: `lute.db` untuk pengguna; database kamus terpisah.
- Paket: PyInstaller, lalu Inno Setup.

## 12. Metrik keberhasilan

| Metrik | Target 1.0 |
|---|---|
| Instalasi sampai membaca pertama | Di bawah 3 menit |
| Uji 5 pengguna non-teknis | Minimal 4 berhasil |
| Alur utama dengan jaringan mati | 100% berjalan |
| Cakupan tes core dan `desktop/` | Minimal 80% |

## 13. Risiko

| Risiko | Mitigasi |
|---|---|
| Cakupan kamus Indonesia rendah | Uji kelayakan di 0.4.0, arti Inggris, impor kamus |
| Installer terlalu besar | Pangkas data kamus, ukur di CI |
| SmartScreen | Code signing sebelum rilis publik |
| Upstream Lute berubah | Perubahan core minimal, dicatat di ADR |

## 14. Pertanyaan terbuka

1. Apakah Inggris sebagai bahasa belajar pertama sudah tepat?
2. Siapa yang menanggung biaya sertifikat signing?
