# DESIGN.md: Lute Desktop

Versi: 0.1 (draft)
Dibaca bersama: `PRD.md` (apa yang dibangun) dan `CLAUDE.md` (bagaimana AI agent bekerja).

---

## 1. Tujuan desain

Lute Desktop harus terasa **ringan, jelas, dan menyenangkan dipakai setiap hari**. Pengguna datang untuk membaca dan belajar, bukan untuk mengagumi antarmuka. Setiap layar harus menjawab satu pertanyaan utama: "apa yang harus saya lakukan sekarang?"

### Prinsip utama

1. **Satu fokus per layar.** Membaca adalah pusat. Elemen lain harus tenang dan tidak mengganggu.
2. **Progres selalu terlihat.** Pengguna harus tahu sudah sampai mana, tanpa harus mencari.
3. **Bimbing, jangan menggurui.** Aplikasi memberi petunjuk dan umpan balik, bukan ceramah.
4. **Ramah untuk pemula.** Tidak ada istilah teknis di antarmuka. Tidak ada langkah konfigurasi.
5. **Tenang di mata.** Warna cerah dipakai untuk aksi dan progres, bukan sebagai dekorasi di mana-mana.
6. **Bisa diakses.** Keyboard, kontras, dan pengurangan animasi dipertimbangkan sejak awal.

## 2. Referensi dan batasannya

### 2.1 Brilliant (brilliant.org)

Brilliant dipakai sebagai referensi **arah pengalaman**, bukan untuk disalin.

**Yang diadopsi:**
- Layout berbasis kartu untuk topik, teks, dan progres
- Hierarki tipografi yang jelas dengan judul besar dan teks isi yang lega
- Ruang kosong (whitespace) yang banyak, sehingga layar tidak padat
- Progres yang terlihat jelas: bar, persentase, dan status penguasaan
- Pendekatan tutor yang membimbing lewat pertanyaan, bukan langsung memberi jawaban
- Karakter pendamping (maskot) sebagai elemen ramah, dengan desain sendiri

**Yang tidak diadopsi:**
- Meniru layout, ilustrasi, logo, nama karakter, atau teks Brilliant
- Memakai nama "Koji" atau karakter apa pun yang mirip dengan milik Brilliant
- Model langganan, paywall, dan elemen gamifikasi berlebihan (streak, liga)
- Mode terang saja. Lute wajib mendukung mode gelap

Catatan: Brilliant dan logonya adalah merek dagang milik pihak lain. Jangan menggunakan merek atau logo mereka di dalam aplikasi, dokumentasi, atau materi promosi.

### 2.2 Referensi UI dari zip (150 screenshot)

Zip berisi desain untuk aplikasi belajar matematika berbasis langganan. Sebagian besar layar tidak relevan untuk Lute.

| Kelompok layar | Keputusan | Alasan |
|---|---|---|
| Dashboard dengan kartu lanjutkan belajar | **Adaptasi** | Pola yang sama dipakai untuk "lanjut membaca" |
| Halaman topik atau kursus dengan unit | **Adaptasi** | Dipakai untuk daftar teks per bahasa atau tema |
| Layar lesson split-view dengan panel AI tutor | **Tunda** | Fitur AI tidak masuk MVP. Layout split bisa dipakai untuk membaca + kamus |
| Ringkasan lesson, skor, dan reward | **Adaptasi** | Dipakai untuk ringkasan sesi membaca |
| Pengaturan akun, preferensi, dan tampilan | **Adaptasi** | Sesuai F-SET di PRD, tanpa bagian akun |
| Login, sign up, dan onboarding | **Buang** | Lute lokal, tanpa akun |
| Paywall, free trial, checkout, dan promo | **Buang** | Di luar scope |
| Streak, liga, dan leaderboard | **Buang** | Bukan bagian dari tujuan produk |
| Form hapus akun dan kuesioner | **Buang** | Tidak ada akun |

Pakai zip hanya untuk **pola tata letak** dan **kepadatan informasi**. Jangan menyalin teks, ikon, atau gaya visual secara langsung.

## 3. Identitas visual

### 3.1 Warna dari logo

Warna diambil dari logo (sampling piksel, perkiraan):

| Nama | Hex (perkiraan) | Sumber di logo |
|---|---|---|
| Indigo dalam | `#363C98` | Sudut kanan bawah |
| Indigo | `#4656AC` | Sudut kiri atas |
| Biru | `#336DAF` | Sisi kanan tengah |
| Cyan | `#36A6CA` | Sudut kanan atas |
| Ungu gelap | `#22195A` (perkiraan) | Bayangan kiri bawah |

Warna ini perlu dikonfirmasi ulang dengan pemilik logo sebelum finalisasi.

### 3.2 Design tokens (warna)

Semua warna didefinisikan sebagai token CSS. Komponen tidak boleh memakai nilai hex langsung.

**Brand**

| Token | Light | Dark | Penggunaan |
|---|---|---|---|
| `--brand-600` | `#4656AC` | `#7E8DEC` | Tombol utama, link, fokus |
| `--brand-700` | `#363C98` | `#9CA8F2` | Hover tombol utama |
| `--brand-accent` | `#36A6CA` | `#5FC8E4` | Aksen, progres, highlight |
| `--brand-gradient` | indigo → cyan | indigo → cyan (lebih gelap) | Hero, header kecil, ikon aplikasi |

**Permukaan dan teks**

| Token | Light | Dark |
|---|---|---|
| `--bg` | `#F7F8FC` | `#12142A` |
| `--surface` | `#FFFFFF` | `#1C1F3A` |
| `--surface-2` | `#EEF1FA` | `#262A4A` |
| `--text` | `#1A1D33` | `#E9ECFA` |
| `--text-muted` | `#5B6180` | `#A3A9C9` |
| `--border` | `#DDE1F0` | `#343961` |

**Warna status (kata)**

Status tidak hanya ditandai dengan warna. Setiap status juga punya ikon dan label teks, supaya tetap jelas untuk pengguna buta warna.

| Status | Token | Light | Dark | Ikon |
|---|---|---|---|---|
| Baru | `--status-new` | `#E2E8F0` (latar) / `#334155` (teks) | `#2B3350` / `#CBD5E1` | `circle` |
| Belajar (1 sampai 2) | `--status-learning` | `#FDE68A` / `#78350F` | `#4A3B12` / `#FCD34D` | `book-open` |
| Hampir hafal (3 sampai 4) | `--status-review` | `#A7F3D0` / `#064E3B` | `#12392E` / `#6EE7B7` | `refresh-cw` |
| Dikenal (5) | `--status-known` | `#BFDBFE` / `#1E3A8A` | `#1B2D52` / `#93C5FD` | `check` |
| Dikuasai (99) | `--status-mastered` | `#DDD6FE` / `#3B0764` | `#2E2452` / `#C4B5FD` | `badge-check` |
| Diabaikan | `--status-ignored` | transparan, teks muted | sama | `minus` |

Kontras teks di setiap pasangan latar/teks harus memenuhi WCAG AA (minimal 4.5:1).

**Warna fungsional**

| Token | Light | Dark | Penggunaan |
|---|---|---|---|
| `--success` | `#047857` | `#34D399` | Konfirmasi, ringkasan selesai |
| `--warning` | `#B45309` | `#FBBF24` | Peringatan yang tidak menghentikan |
| `--danger` | `#B91C1C` | `#F87171` | Hapus, error |
| `--info` | `#1D4ED8` | `#93C5FD` | Tips, catatan |

### 3.3 Tipografi

| Peran | Font | Lisensi | Catatan |
|---|---|---|---|
| UI (judul, tombol, label) | Plus Jakarta Sans | SIL OFL 1.1 | Ramah dan modern. Dipakai bobot 500, 600, 700 |
| UI (teks isi pendek) | Inter | SIL OFL 1.1 | Sangat terbaca di layar kecil. Dipakai untuk keterangan dan tabel |
| Teks bacaan (reader) | Literata | SIL OFL 1.1 | Nyaman untuk teks panjang. Bisa diganti pengguna |
| Monospace (kode, ID) | JetBrains Mono | SIL OFL 1.1 | Hanya untuk teks teknis di log atau error ID |

Semua font di-bundel secara lokal dalam format `woff2`. Aplikasi tidak boleh memuat font dari internet.

Skala tipografi (rem, dengan basis 16px):

| Token | Ukuran | Line height | Penggunaan |
|---|---|---|---|
| `--text-xs` | 0.75rem | 1.4 | Label kecil, tag |
| `--text-sm` | 0.875rem | 1.5 | Keterangan, metadata |
| `--text-base` | 1rem | 1.6 | Teks UI standar |
| `--text-lg` | 1.125rem | 1.6 | Subjudul |
| `--text-xl` | 1.5rem | 1.3 | Judul seksi |
| `--text-2xl` | 2rem | 1.2 | Judul halaman |
| `--text-reader` | 1.125rem (dapat diatur 1rem sampai 1.75rem) | 1.8 | Teks bacaan |

### 3.4 Spacing, radius, dan elevasi

- **Spacing:** kelipatan 4px. Gunakan skala `4, 8, 12, 16, 24, 32, 48, 64`.
- **Radius:** kartu 16px, tombol dan input 10px, chip 999px (pill), popup 14px.
- **Elevasi:** dua tingkat saja. `shadow-sm` untuk kartu, `shadow-lg` untuk popup dan dialog. Di dark mode, gunakan perbedaan warna permukaan dan border, bukan bayangan tebal.

### 3.5 Motion

- Durasi standar 150ms untuk hover dan fokus, 200ms sampai 250ms untuk popup dan panel.
- Easing: `cubic-bezier(0.2, 0, 0, 1)`.
- Animasi hanya untuk memberi umpan balik (misalnya perubahan status kata, atau progres naik). Tidak ada animasi dekoratif yang berulang.
- Hormati `prefers-reduced-motion`. Jika aktif, semua transisi berhenti dan confetti tidak ditampilkan.

## 4. Library dan tools

Semua library di bawah berlisensi gratis dan permisif (MIT, ISC, BSD, atau OFL). Semua dimasukkan ke repo dan di-bundel, karena aplikasi harus bisa berjalan offline.

| Kebutuhan | Pilihan | Lisensi | Alasan |
|---|---|---|---|
| Styling dasar | **Tailwind CSS v4** (standalone CLI) | MIT | Build CSS saat development, hasilnya file statis. Tidak perlu Node saat runtime |
| Komponen siap pakai | **DaisyUI** (plugin Tailwind) | MIT | Tombol, modal, kartu, toast, tabs, progress, badge, toggle, dan tema light/dark siap pakai. Bisa diubah lewat token |
| Interaksi server-driven | **HTMX** | BSD-2-Clause | Memperbarui bagian halaman dari Flask tanpa menulis banyak JavaScript |
| State kecil di browser | **Alpine.js** | MIT | Popup, dropdown, tab kecil, dan validasi form ringan |
| Ikon utama | **Lucide** | ISC | Garis bersih, konsisten, dan mudah dibaca di ukuran kecil |
| Ikon tambahan (aksen) | **Phosphor Icons** (bobot duotone) | MIT | Dipakai hanya untuk ilustrasi kecil atau kartu kosong |
| Grafik dashboard | **Chart.js** | MIT | Grafik batang dan garis sederhana, sudah umum dipakai |
| Efek selesai | **canvas-confetti** | ISC | Dipakai saat sesi selesai. Nonaktif jika reduced-motion |
| Font | Lihat 3.3 | OFL | Semua font di-bundel secara lokal |

### 4.1 Aturan pemakaian library

1. **Vendor semua file.** Simpan file minified di `desktop/ui/static/vendor/<nama>/<versi>/`. Jangan memakai CDN.
2. **Pin versi.** Catat versi di `desktop/ui/static/vendor/VERSIONS.md` dan lisensi di folder masing-masing.
3. **Tailwind dibangun saat build**, bukan saat aplikasi dijalankan. Output `app.css` dimasukkan ke installer.
4. **Jangan menambah library baru** tanpa ADR, terutama yang butuh Node runtime atau framework SPA besar (React, Vue). Itu bertentangan dengan arsitektur Flask dan pywebview.
5. **Ikon hanya dari satu set utama** (Lucide). Phosphor hanya untuk aksen yang disetujui.

### 4.2 Yang sengaja tidak dipakai

- **shadcn/ui** dan **Radix**: berbasis React, tidak cocok dengan stack Flask.
- **Bootstrap**: sah, tetapi gaya defaultnya mudah dikenali dan sulit dibuat khas.
- **Material Design (MUI)**: berbasis React.
- **Ilustrasi berbayar atau berlisensi dengan syarat atribusi wajib** (misalnya beberapa set dari Storyset): hindari kecuali ada persetujuan dan atribusi yang jelas.
- **Ilustrasi dari sumber yang tidak jelas lisensinya**: jangan dipakai.

## 5. Layout aplikasi

### 5.1 Jendela

- Ukuran default: 1200 × 800.
- Ukuran minimum: 960 × 640. Di bawah itu, sidebar otomatis tertutup.
- Judul jendela: "Lute".

### 5.2 Struktur utama (AppShell)

```
┌────────┬───────────────────────────────────────────┐
│        │  Topbar: judul halaman, pencarian, tema   │
│ Sidebar├───────────────────────────────────────────┤
│        │                                           │
│ Beranda│  Konten utama                             │
│ Teks   │  (maks. lebar 960px untuk bacaan,         │
│ Kata   │   1200px untuk dashboard)                 │
│ Statistik                                          │
│ Pengaturan                                         │
│        │                                           │
└────────┴───────────────────────────────────────────┘
```

- Sidebar lebar 232px, bisa dikecilkan menjadi 64px (hanya ikon).
- Item sidebar: Beranda, Teks saya, Kosakata, Statistik, Pengaturan. Bahasa aktif ditampilkan di bagian atas sidebar.
- Kosakata adalah daftar kata dengan status. Ini berbeda dari Teks saya.

### 5.3 Halaman membaca (Reader)

Ini halaman terpenting. Aturannya:

- Sidebar otomatis dikecilkan menjadi mode ikon agar fokus.
- Teks memakai font `--text-reader`, lebar kolom maksimal 680px, di tengah.
- Setiap kata yang belum dikenal diberi latar status. Kata yang sudah dikuasai tidak diberi latar mencolok.
- Klik kata membuka panel kecil di samping kanan (desktop) atau popup di bawah kata (jika ruang cukup).
- Toolbar mengambang di bagian bawah: ukuran font, tema, tombol "tandai selesai", dan progres bar.
- Progres membaca terlihat sebagai bar tipis di atas layar.

### 5.4 Panel kata (Term Popup)

Komponen paling sering dipakai. Isinya:

1. Kata dan bentuk dasarnya (lemma), dengan pengucapan jika tersedia.
2. Arti dari kamus, dengan opsi mengedit arti.
3. Pilihan status dalam bentuk segmented control, berisi ikon dan label. Ada shortcut 1 sampai 5, dan 0 untuk "dikuasai".
4. Kolom catatan (opsional).
5. Tombol tutup. Escape juga menutup panel.

### 5.5 Dashboard (Beranda)

Susunan dari atas ke bawah:
1. Salam singkat dan bahasa aktif.
2. Kartu "Lanjutkan membaca" dengan teks terakhir dan bar progres.
3. Ringkasan status kata dalam empat kartu kecil.
4. Grafik aktivitas harian (7 atau 30 hari).
5. Daftar teks terbaru.

Jika belum ada data, tampilkan empty state dengan ajakan "Tambah teks pertama" dan tombol teks contoh.

## 6. Komponen inventaris

| Komponen | Sumber | Catatan |
|---|---|---|
| Button (primary, secondary, ghost, danger) | DaisyUI, dengan token | Ukuran sm, md, lg. Ikon di kiri atau kanan |
| Card | DaisyUI | Radius 16px, padding 24px |
| Input dan textarea | DaisyUI | Label selalu terlihat, bukan hanya placeholder |
| Segmented control (status kata) | Custom dengan Alpine | Tiap opsi punya ikon dan label |
| Modal dan dialog | DaisyUI dialog | Fokus terjebak di dalam, Escape menutup |
| Toast | DaisyUI | Posisi kanan bawah, otomatis hilang 4 detik |
| Progress bar | DaisyUI | Dengan label persentase |
| Tabs | DaisyUI | Untuk pengaturan dan statistik |
| Empty state | Custom | Ikon Lucide besar, judul, satu kalimat, satu tombol |
| Error dialog (startup) | Native dialog pywebview, teks Indonesia | Menampilkan kode error, bukan traceback |
| Chart | Chart.js | Warna dari token, label selalu ada |
| Confetti | canvas-confetti | Hanya saat sesi selesai |
| Sidebar | Custom | Mode lebar dan mode ikon |
| Toggle tema | DaisyUI theme-controller | Mengikuti sistem secara default |

## 7. Ikonografi

- **Set utama:** Lucide.
- **Ukuran:** 16px (dalam teks), 20px (tombol dan item sidebar), 24px (judul kartu), 48px (empty state).
- **Stroke:** 1.75 untuk ukuran 20 dan 24, 2 untuk ukuran 16.
- **Warna:** `currentColor`. Warna ikon mengikuti teks, kecuali pada status kata.

### 7.1 Peta ikon

| Fungsi | Ikon Lucide |
|---|---|
| Beranda | `house` |
| Teks saya | `book-open-text` |
| Kosakata | `languages` |
| Statistik | `chart-column` |
| Pengaturan | `settings` |
| Tambah | `plus` |
| Hapus | `trash-2` |
| Edit | `pencil` |
| Cari | `search` |
| Tema | `sun-moon` |
| Ekspor | `download` |
| Impor | `upload` |
| Selesai | `circle-check` |
| Peringatan | `triangle-alert` |
| Info | `info` |
| Tutup | `x` |
| Status baru | `circle` |
| Status belajar | `book-open` |
| Status hampir hafal | `refresh-cw` |
| Status dikenal | `check` |
| Status dikuasai | `badge-check` |
| Status diabaikan | `minus` |

Aturan: setiap ikon interaktif harus punya `aria-label` atau teks yang terlihat.

## 8. Ilustrasi dan maskot

- Ilustrasi kecil untuk empty state dan layar sukses. Pilih satu gaya dan pakai konsisten.
- Pilihan sumber: ilustrasi buatan sendiri, atau ilustrasi dengan lisensi CC0 (misalnya set dari Open Doodles). Verifikasi lisensi sebelum dipakai.
- Maskot (opsional) boleh dibuat sendiri. Bentuknya bisa terinspirasi dari seruling atau gelombang suara di logo, bukan dari karakter lain. Beri nama dan kepribadian yang berbeda dari produk apa pun.
- Maskot hanya muncul di onboarding, empty state, dan ringkasan selesai. Tidak muncul di halaman membaca.

## 9. Pola interaksi

### 9.1 Keyboard

| Aksi | Tombol |
|---|---|
| Buka panel kata | Klik kata, atau Enter saat kata difokuskan |
| Ubah status kata | 1 sampai 5, 0 untuk dikuasai, I untuk diabaikan |
| Pindah ke kata berikutnya | Panah kanan atau Tab |
| Tutup panel | Escape |
| Cari | Ctrl+K (Cmd+K di macOS) |
| Ganti tema | Ctrl+Shift+L (Cmd+Shift+L di macOS) |
| Buka pengaturan | Ctrl+, (Cmd+, di macOS) |

Semua shortcut tampil di menu Bantuan.

### 9.2 Umpan balik

- Perubahan status kata langsung terlihat di teks, tanpa tombol simpan.
- Simpan otomatis dengan indikator kecil "Tersimpan" di topbar.
- Aksi destruktif (hapus teks, reset) selalu meminta konfirmasi dengan dialog.
- Setelah hapus, tampilkan toast dengan tombol "Urungkan" selama 5 detik jika memungkinkan.

### 9.3 Bahasa dan teks

- Semua teks UI berbahasa Indonesia atau Inggris, sesuai pengaturan.
- Kalimat singkat, kata kerja di awal, tanpa istilah teknis.
- Contoh: "Tambah teks", bukan "Import dokumen ke basis data".
- Pesan error: apa yang terjadi, apa yang bisa dilakukan, dan kode error untuk laporan.

## 10. Aksesibilitas

- Kontras teks minimal 4.5:1 (WCAG AA). Ikon dan indikator minimal 3:1.
- Fokus terlihat di semua elemen interaktif (ring 2px, warna `--brand-600`).
- Target klik minimal 36 × 36px. Di sentuhan layar (jika ada), 44 × 44px.
- Tidak ada informasi yang hanya disampaikan lewat warna.
- Semua gambar punya `alt`. Ikon dekoratif punya `aria-hidden="true"`.
- Ukuran teks bacaan bisa diatur pengguna.
- Diuji dengan navigasi keyboard penuh sebelum setiap rilis.

## 11. Responsif

Aplikasi desktop, jadi fokus pada lebar 960px sampai 1920px. Tidak ada tampilan mobile di MVP. Namun:

- Layout harus tetap rapi saat jendela dikecilkan sampai 960px.
- Di bawah 1100px, sidebar otomatis mode ikon.
- Panel kata berpindah dari samping ke bawah jika ruang sempit.

## 12. Struktur file

```
desktop/ui/
├── templates/          Jinja2, satu template per halaman dan partial
├── static/
│   ├── css/
│   │   ├── tokens.css  Satu-satunya tempat nilai warna, font, dan spacing
│   │   └── app.css     Hasil build Tailwind (jangan diedit manual)
│   ├── fonts/          File woff2 dari font di 3.3
│   ├── icons/          Ikon Lucide yang dipakai (SVG)
│   └── vendor/         HTMX, Alpine, Chart.js, canvas-confetti (dengan VERSIONS.md)
└── tailwind.config.*   Hanya memetakan token ke utility class
```

## 13. Checklist untuk AI agent

Sebelum menganggap tampilan selesai:

- [ ] Hanya memakai token dari `tokens.css`, tidak ada hex langsung di komponen
- [ ] Mode terang dan gelap sama-sama diuji
- [ ] Setiap status kata punya warna, ikon, dan label
- [ ] Tidak ada request ke internet saat halaman dimuat (cek di tab Network)
- [ ] Font dan ikon berasal dari file lokal
- [ ] Fokus keyboard terlihat dan urutannya logis
- [ ] Teks tidak terpotong di lebar 960px
- [ ] Animasi dimatikan saat reduced-motion aktif
- [ ] Tidak ada elemen dari Brilliant atau dari zip yang disalin langsung
- [ ] Lisensi setiap aset baru sudah dicatat di `VERSIONS.md`

## 14. Pertanyaan terbuka

1. Apakah ikon aplikasi tetap seruling? Jika ganti ke lute, palet dan maskot perlu disesuaikan.
2. Apakah maskot dibuat? Jika ya, siapa yang menggambar?
3. Apakah ingin dukungan layar sentuh di MVP?
4. Apakah Literata cukup untuk bahasa yang didukung, atau perlu font tambahan untuk aksara non-Latin?
5. Setuju dengan palet status dari 3.2, atau mau versi yang lebih netral?

---

## Catatan revisi (implementasi M2)

- Dark `--brand-600` diubah dari `#7C8BEA` ke `#7E8DEC`: kontras di atas `--surface-2` naik dari 4,46:1 ke 4,57:1 (batas WCAG AA 4,5:1). Dicek otomatis oleh `tests/unit/desktop/test_tokens.py`.
- Ditambahkan token `--hero-from`, `--hero-to`, `--on-hero` untuk kartu "Lanjutkan membaca". Gradien merek penuh (indigo ke cyan) tidak dipakai di belakang teks karena cyan terang tidak memenuhi kontras dengan teks putih.
- Tailwind dan DaisyUI belum dipakai pada irisan pertama ini: Beranda dan kerangka memakai CSS biasa di atas `tokens.css`. Lihat `docs/adr/0003-ui-layer.md`.
