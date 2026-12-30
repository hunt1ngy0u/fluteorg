# Roadmap Fluteorg

Fluteorg adalah versi desktop khusus Windows dari LuteOrg (lute-v3) yang bekerja **sepenuhnya offline**: database lokal, kamus lokal, semua proses di komputer pengguna.
Cakupan produk ada di [`PRD.md`](../PRD.md). Aturan pengerjaan ada di [`CLAUDE.md`](../CLAUDE.md).

## Aturan versi

Memakai SemVer. Sebelum 1.0, setiap tema besar menaikkan angka minor (`0.x.0`) dan perbaikan menaikkan patch (`0.x.y`). Versi dianggap selesai hanya jika semua kriteria lulusnya terpenuhi, bukan berdasarkan tanggal. Tag `v*` memicu build installer.

## Ringkasan

| Versi | Tema | Status |
|---|---|---|
| 0.1.0 | Fondasi desktop shell | Selesai |
| 0.2.0 | Identitas Fluteorg dan UI baru | Sedang dikerjakan |
| 0.3.0 | Offline penuh | Direncanakan |
| 0.4.0 | Mesin kamus lokal | Direncanakan |
| 0.5.0 | Reader dan panel kata | Direncanakan |
| 0.6.0 | Paket kamus bawaan | Direncanakan |
| 0.7.0 | Halaman lain (Teks, Kosakata, Statistik, Pengaturan) | Direncanakan |
| 0.8.0 | Cadangan dan keamanan data | Direncanakan |
| 0.9.0 | Beta | Direncanakan |
| 1.0.0 | Rilis stabil | Direncanakan |
| 1.1.0 | Bahasa dan format kamus tambahan | Setelah 1.0 |

## 0.1.0: Fondasi desktop shell

Sudah ada di repo:
- Jendela pywebview, server waitress di `127.0.0.1` dengan port acak, satu instance.
- Database dan `config.json` dibuat otomatis, dialog error ramah, log lokal.
- Sidebar, topbar, dan Beranda versi pertama (mode terang dan gelap).
- Spec PyInstaller, skrip Inno Setup, workflow build Windows.

Sisa sebelum diberi tag:
- [x] Jalankan workflow `desktop-build` dan pastikan installer `.exe` terbentuk.
- [x] Uji installer di Windows bersih tanpa Python.
- [x] Perbaiki `ci.yml`: hanya berjalan untuk `develop`/`master`, padahal branch utama `main`.
- [x] Keluarkan `packaging/Output/*.exe` dan `test_data/` dari Git, lalu masukkan ke `.gitignore`.

## 0.2.0: Identitas Fluteorg dan UI baru

- [x] Ganti ikon aplikasi, installer, jendela, dan favicon dengan ikon seruling hijau.
- [x] Pasang Tailwind CSS v4 (CLI mandiri) dan daisyUI v5, versi dikunci; tambah perintah `invoke desktop-css` dan langkahnya di CI (ADR 0004).
- [x] Pindahkan sidebar, topbar, dan Beranda ke komponen daisyUI dengan ikon Lucide.
- [x] Tulis ulang `tokens.css` mengikuti PRD bagian 8 (gaya ChatGPT: netral, garis tipis, tanpa bayangan).
- [x] Sidebar 260px tanpa logo, font sistem untuk UI.
- [x] Kolom konten 768px.
- [x] Beranda disesuaikan dengan gaya baru.
- [x] Perbaiki `tests/unit/desktop/test_tokens.py`: tes mengikuti token baru (`var()`).
- [x] Pindahkan warna yang ditulis langsung di `lute-redesign.css` ke `tokens.css`.
- [x] Pindahkan `DESIGN.md` baru dari root ke `docs/DESIGN.md`, menggantikan versi lama.
- [ ] Setujui ADR 0002 (nama folder data `Fluteorg`).
- [x] Hapus sisa paket non-Windows: `packaging/linux/`, `fluteorg.icns`, dan bagian macOS di spec PyInstaller.

**Lulus jika:** tidak ada sisa warna indigo, kontras memenuhi WCAG AA di kedua tema (tes token), ikon tajam di 16px sampai 256px.

Belum lulus: seruling kurang jelas pada ikon 16–32px, dan tampilan baru belum diperiksa di Windows.

## 0.3.0: Offline penuh

- [ ] ADR 0005: kebijakan offline.
- [ ] Sembunyikan dan blokir dari `desktop/`: kamus web, pencarian gambar Bing, impor teks dari URL.
- [ ] Ganti tautan bantuan online dengan halaman bantuan lokal.
- [ ] Tambah Content-Security-Policy agar halaman hanya memuat sumber dari aplikasi sendiri.
- [ ] Tes yang menggagalkan setiap koneksi selain loopback.
- [ ] Installer Windows menyertakan WebView2 Runtime versi offline.

**Lulus jika:** dengan jaringan dimatikan, instalasi di mesin bersih dan alur utama berjalan tanpa error, dan pemantauan jaringan tidak menunjukkan koneksi keluar.

## 0.4.0: Mesin kamus lokal

- [ ] ADR 0006: skema kamus, sumber data, lisensi.
- [ ] Uji kelayakan data: ukur cakupan arti Inggris → Indonesia pada sampel teks sungguhan, dan ukur ukuran berkasnya.
- [ ] Database kamus terpisah dari `lute.db`.
- [ ] Layanan pencarian: cocok persis, tanpa beda huruf besar/kecil, lalu bentuk dasar (misalnya *running* → *run*).
- [ ] Impor kamus milik pengguna: TSV dan StarDict.

**Lulus jika:** pencarian di bawah 100 ms pada kamus uji dan impor berkas rusak tidak merusak data.

## 0.5.0: Reader dan panel kata

- [ ] Halaman membaca gaya baru, satu kolom di tengah.
- [ ] Panel kata menampilkan hasil kamus lokal, arti buatan sendiri, status, dan catatan.
- [ ] Pintasan keyboard: 1 sampai 5, 0, I, Escape, panah.
- [ ] Mode gelap untuk reader.

**Lulus jika:** alur tempel teks → klik kata → ubah status berjalan penuh dengan keyboard, dan perilaku status Lute tidak berubah.

## 0.6.0: Paket kamus bawaan

- [ ] Skrip build yang mengubah data sumber (hasil uji 0.4.0) menjadi database kamus.
- [ ] Paket Inggris → Inggris dan Inggris → Indonesia ikut di dalam installer.
- [ ] Layar "Tentang" menampilkan atribusi dan lisensi data.
- [ ] Manajemen kamus: aktifkan, urutkan, hapus, tambah.
- [ ] Halaman pilihan kamus di Inno Setup: bawaan (default) atau kamus sendiri dengan pemilih berkas.
- [ ] Impor kamus pilihan saat aplikasi pertama dibuka, dengan progres dan penanganan gagal.
- [ ] Uji: pilihan bawaan, kamus sendiri, berkas rusak atau terhapus, instalasi senyap, upgrade.

**Lulus jika:** menekan Next terus di installer menghasilkan arti kata tanpa mengatur apa pun, kamus sendiri yang dipilih aktif setelah aplikasi dibuka, dan installer tetap di bawah 300 MB.

## 0.7.0: Halaman lain

- [ ] Teks saya, Kosakata, Statistik, Bahasa, Pengaturan memakai gaya baru.
- [ ] Tidak ada lagi tampilan `.fl-legacy`.
- [ ] Pencarian global (Ctrl+K).
- [ ] Antarmuka Indonesia dan Inggris lengkap.

## 0.8.0: Cadangan dan keamanan data

- [ ] Ekspor satu berkas: database, gambar, audio, pengaturan, kamus impor.
- [ ] Pulihkan dari GUI, dengan cadangan otomatis sebelum menimpa.
- [ ] Cadangan otomatis sebelum migrasi database.
- [ ] Impor cadangan atau database dari Lute 3.

**Lulus jika:** ekspor → hapus folder data → impor mengembalikan data yang sama.

## 0.9.0: Beta

- [ ] Uji lima pengguna non-teknis (minimal empat berhasil tanpa bantuan).
- [ ] Jendela muncul dalam 5 detik; uji teks panjang.
- [ ] Audit aksesibilitas keyboard dan kontras.
- [ ] Uji instal, upgrade, dan uninstall di Windows 10 dan 11.

## 1.0.0: Rilis stabil

- [ ] Tidak ada bug kehilangan data atau crash saat peluncuran yang masih terbuka.
- [ ] Keputusan code signing diambil.
- [ ] Panduan pengguna lokal dan catatan rilis.

## Setelah 1.0

- **1.1.0:** bahasa tambahan dan parser (Mandarin, Jepang, Thai, Khmer), masing-masing dengan paket kamus.
- **2.0 (dijajaki, belum dijanjikan):** bantuan AI yang berjalan lokal.

## Risiko utama

| Risiko | Versi | Mitigasi |
|---|---|---|
| Arti bahasa Indonesia dari data terbuka kurang lengkap | 0.4.0 | Ukur dulu; cadangan: arti Inggris dan impor kamus sendiri |
| Ukuran installer membengkak karena kamus | 0.6.0 | Simpan hanya kolom yang dipakai, ukur di CI |
| WebView2 tidak ada di Windows lama | 0.3.0 | Sertakan runtime offline, hitung ukurannya |
| Parser Jepang butuh MeCab | 1.1.0 | Bundel MeCab atau tunda bahasa Jepang |
