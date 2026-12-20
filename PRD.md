# PRD: Lute Desktop

Versi: 0.1 (draft)
Status: Draft untuk dibangun dengan bantuan AI agent
Lisensi dasar: MIT (turunan dari LuteOrg/lute-v3)

---

## 1. Ringkasan

Lute Desktop adalah aplikasi desktop untuk belajar bahasa asing dengan cara membaca teks. Pengguna memasukkan teks yang ingin dibaca, mengklik kata yang belum dikenal, melihat artinya, dan menandai status hafalannya. Aplikasi ini berbasis Lute v3 (Python/Flask), tetapi dikemas sebagai aplikasi desktop biasa.

Aturan paling penting dari produk ini:

> Pengguna cukup menjalankan installer, lalu aplikasi langsung terbuka. Tidak ada terminal, tidak ada instalasi Python, tidak ada file konfigurasi, dan tidak ada langkah setup manual.

## 2. Latar belakang dan masalah

- Lute v3 kuat secara fitur, tetapi cara pemasangannya masih teknis. Pengguna harus menginstal Python, menjalankan perintah di terminal, dan membuka browser ke alamat lokal.
- Banyak pelajar bahasa tidak nyaman dengan langkah teknis tersebut, sehingga fitur yang sebenarnya bermanfaat tidak mereka gunakan.
- Produk ini menjembatani kekuatan Lute dengan pengalaman aplikasi desktop yang sederhana.

## 3. Tujuan

### 3.1 Tujuan produk
1. Pengguna bisa mulai belajar dalam waktu kurang dari 3 menit sejak installer selesai diunduh.
2. Pengguna bisa membaca teks, menandai kata, dan melihat progres belajarnya tanpa membuka terminal atau browser.
3. Semua data tersimpan di komputer pengguna sendiri.

### 3.2 Tujuan non-produk
- Mengganti Lute v3 sebagai proyek upstream. Lute Desktop adalah turunan yang tetap menghormati lisensi dan kontribusi upstream.
- Membangun layanan cloud, akun, atau sinkronisasi.

## 4. Target pengguna

| Persona | Deskripsi | Kebutuhan utama |
|---|---|---|
| Pelajar mandiri | Belajar bahasa asing untuk ujian atau hobi | Mulai cepat, tidak ribet, progres terlihat |
| Pembaca serius | Suka membaca novel atau artikel dalam bahasa target | Teks panjang, kamus cepat, nyaman dibaca |
| Pengajar kecil | Menyiapkan teks untuk murid | Input teks mudah, bisa menyimpan daftar kata |

Asumsi: pengguna tidak paham teknologi. Mereka tidak tahu apa itu Python, Flask, atau port.

## 5. Ruang lingkup

### 5.1 Termasuk (MVP)
- Installer untuk Windows, macOS, dan Linux
- Aplikasi berjalan sebagai jendela desktop biasa
- Tambah, lihat, dan hapus teks
- Halaman membaca dengan kata yang bisa diklik
- Popup kata: lihat arti, ubah status, tambah catatan
- Status kata (contoh: baru, sedang dipelajari, sudah dikenal, sudah dikuasai)
- Dashboard: jumlah kata per status, teks terakhir dibaca, aktivitas harian sederhana
- Pengaturan dasar: tampilan (terang/gelap), ukuran font, bahasa antarmuka
- Ekspor dan impor data pengguna (file cadangan)
- Pengecekan pembaruan secara manual

### 5.2 Tidak termasuk (MVP)
- Login, akun, langganan, pembayaran
- Sinkronisasi antar perangkat dan layanan cloud
- Fitur tutor AI (bisa dipertimbangkan di versi berikutnya)
- Mode multi-pengguna dalam satu komputer
- Aplikasi mobile

## 6. Persyaratan fungsional

### 6.1 Instalasi dan peluncuran (prioritas tertinggi)

| ID | Persyaratan |
|---|---|
| F-INS-01 | Installer tersedia sebagai `.exe` (Windows), `.dmg` (macOS), dan `.AppImage` atau `.deb` (Linux) |
| F-INS-02 | Installer tidak meminta pengguna menginstal Python, Node, atau dependensi lain |
| F-INS-03 | Setelah instalasi, aplikasi bisa dibuka dari menu Start, Launchpad, atau aplikasi biasa |
| F-INS-04 | Saat pertama kali dibuka, aplikasi langsung menampilkan jendela. Tidak ada wizard konfigurasi yang wajib diisi |
| F-INS-05 | Database dibuat otomatis saat pertama kali dijalankan, termasuk menjalankan migrasi |
| F-INS-06 | Server internal berjalan di `127.0.0.1` dengan port acak yang bebas. Pengguna tidak perlu tahu port-nya |
| F-INS-07 | Hanya satu instance aplikasi yang berjalan. Jika dibuka lagi, jendela yang sudah ada akan difokuskan |
| F-INS-08 | Uninstall menghapus program. Data pengguna tetap ada kecuali pengguna memilih untuk menghapusnya |

### 6.2 Data dan penyimpanan

| ID | Persyaratan |
|---|---|
| F-DAT-01 | Data disimpan di folder standar OS (lihat bagian 8) |
| F-DAT-02 | Semua data disimpan lokal dalam SQLite |
| F-DAT-03 | Pengaturan default sudah tertanam. Pengguna tidak wajib mengubah file apa pun |
| F-DAT-04 | Ekspor menghasilkan satu file cadangan. Impor membaca file yang sama |

### 6.3 Membaca dan belajar

| ID | Persyaratan |
|---|---|
| F-READ-01 | Pengguna bisa menempelkan teks atau membuka file `.txt` |
| F-READ-02 | Setiap kata bisa diklik. Kata yang sudah dikenal ditandai warnanya sesuai status |
| F-READ-03 | Klik kata menampilkan popup berisi arti, status, dan catatan |
| F-READ-04 | Perubahan status langsung tersimpan |
| F-READ-05 | Pengguna bisa menandai seluruh teks sebagai sudah dibaca |

### 6.4 Kamus

| ID | Persyaratan |
|---|---|
| F-DICT-01 | Kamus bawaan tersedia tanpa konfigurasi untuk bahasa yang didukung MVP |
| F-DICT-02 | Pengguna bisa menambah atau mengubah arti kata secara manual |
| F-DICT-03 | Kamus eksternal bersifat opsional dan diatur lewat GUI, bukan file konfigurasi |

### 6.5 Dashboard dan statistik

| ID | Persyaratan |
|---|---|
| F-DASH-01 | Dashboard menampilkan jumlah kata per status |
| F-DASH-02 | Dashboard menampilkan daftar teks terakhir dibaca |
| F-DASH-03 | Statistik harian ditampilkan dalam bentuk sederhana |

### 6.6 Pengaturan

| ID | Persyaratan |
|---|---|
| F-SET-01 | Pengaturan bisa diubah dari dalam aplikasi |
| F-SET-02 | Pengaturan tidak pernah memerlukan edit file manual |

## 7. Persyaratan non-fungsional

| Kategori | Target |
|---|---|
| Waktu peluncuran | Jendela muncul dalam 5 detik pada laptop menengah (kira-kira 8 GB RAM, SSD) |
| Ukuran instalasi | Di bawah 300 MB per platform (perlu dicek setelah bundling) |
| Offline | Semua fitur inti berjalan tanpa internet |
| Privasi | Tidak ada data pengguna yang dikirim keluar tanpa persetujuan eksplisit |
| Keamanan | Server lokal hanya menerima koneksi dari `127.0.0.1`. Tidak ada port terbuka ke jaringan |
| Keandalan | Data tidak hilang jika aplikasi ditutup paksa. Pakai transaksi SQLite |
| Aksesibilitas | Navigasi keyboard untuk aksi utama. Kontras teks memenuhi WCAG AA |
| Lokalisasi | Antarmuka dalam Bahasa Indonesia dan Inggris pada MVP |
| Log | Log disimpan di folder data, dengan rotasi, dan bisa dibuka dari menu bantuan |

## 8. Lokasi data (standar OS)

| OS | Lokasi |
|---|---|
| Windows | `%APPDATA%\Lute\` |
| macOS | `~/Library/Application Support/Lute/` |
| Linux | `~/.local/share/lute/` |

Isi folder: `lute.db` (database), `config.json` (dibuat otomatis, bukan wajib diedit), `logs/`, `backups/`.

## 9. Alur pengguna utama

1. Pengguna mengunduh installer dan menjalankannya.
2. Pengguna membuka aplikasi.
3. Dashboard kosong muncul dengan tombol "Tambah teks". Ada teks contoh opsional untuk dicoba.
4. Pengguna menempelkan teks, lalu membukanya.
5. Pengguna mengklik kata, mengubah statusnya, dan menutup popup.
6. Kembali ke dashboard, progres terlihat.

Target: alur di atas selesai tanpa membaca dokumentasi.

## 10. Arsitektur singkat

- Core: kode Lute (parsing, term, status, kamus), tidak tergantung GUI.
- Adapter: Flask routes atau API internal, berjalan di thread terpisah.
- GUI: jendela pywebview yang memuat halaman dari server lokal.
- Packaging: PyInstaller atau briefcase untuk membuat bundel, lalu installer per OS.
- Detail keputusan dicatat di `docs/adr/`.

## 11. Metrik keberhasilan

| Metrik | Target MVP |
|---|---|
| Waktu dari instalasi ke halaman membaca pertama | Di bawah 3 menit tanpa bantuan |
| Instalasi tanpa error di Windows, macOS, dan Linux | 100% pada daftar uji |
| Tes uji pengguna dengan 5 orang non-teknis | Minimal 4 dari 5 berhasil menyelesaikan alur utama tanpa bantuan |
| Crash saat peluncuran | Kurang dari 1% sesi |
| Cakupan tes otomatis pada core | Minimal 80% |

## 12. Milestone

| Fase | Output |
|---|---|
| M0 | Lute berjalan lokal, tes hijau, peta modul selesai |
| M1 | Shell pywebview berjalan dari kode sumber, tanpa terminal untuk pengembang |
| M2 | Fitur membaca dan popup kata lengkap |
| M3 | Dashboard, pengaturan, ekspor dan impor |
| M4 | Installer Windows dan macOS, diuji di mesin bersih |
| M5 | Installer Linux, CI untuk build otomatis, rilis beta |

## 13. Risiko

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Dependensi NLP berat membuat installer besar | Unduhan lama, ukuran di atas target | Pilih bahasa MVP, bundel hanya tokenizer yang dipakai, ukur sejak M1 |
| Peringatan keamanan dari Windows SmartScreen | Pengguna takut menjalankan aplikasi | Tanda tangan kode (code signing) sebelum rilis publik |
| macOS memblokir aplikasi yang tidak di-notarize | Aplikasi tidak bisa dibuka | Notarization memerlukan akun Apple Developer |
| Port atau firewall bermasalah | Jendela kosong | Port acak, deteksi kegagalan, pesan error ramah di dialog |
| Desain dari pihak ketiga dipakai langsung | Masalah hak cipta | Buat design system sendiri, pakai referensi hanya sebagai inspirasi |
| Upstream Lute berubah | Kode turunan sulit diperbarui | Simpan perubahan core seminimal mungkin, catat di ADR |

## 14. Pertanyaan terbuka

1. Bahasa apa yang didukung di MVP? Rekomendasi: satu bahasa dulu.
2. Apakah kamus bawaan boleh dibundel? Perlu cek lisensi data kamus.
3. Apakah ikon tetap seruling, atau diganti ke lute?
4. Apakah tutor AI masuk roadmap versi 2?
5. Siapa yang menanggung biaya sertifikat signing dan akun Apple Developer?
