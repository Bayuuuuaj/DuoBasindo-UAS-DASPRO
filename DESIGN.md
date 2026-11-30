# Design System & Direction: DuoBasindo

> Project: DuoBasindo - Platform Edukasi Gamifikasi Bahasa Isyarat Indonesia (BISINDO)  
> Standard: AntiSlop Design Filter & Craftsmanship Standard (UPI Kampus Cibiru)

---

## 1. Identity & Character
- **Product Name**: DuoBasindo
- **Domain**: Edukasi Interaktif Bahasa Isyarat Indonesia (BISINDO) untuk Pemrograman Dasar (DASPRO)
- **Soul & Personality**: Ramah, edukatif, playful, suportif, dan terstruktur (mengadopsi ritme gamifikasi Duolingo tanpa AI-slop).
- **Core Value**: Menghadirkan simulator isyarat tangan 2D berbasis vektor matematis pada Tkinter Canvas dengan zero-dependency dan aksesibilitas ramah pemula.

---

## 2. Liveliness Dials
- **ENERGY: 2** (Antarmuka ramah belajar dengan aksen hijau emerald Duolingo, visualisasi koin emas, nyawa hati merah, dan audio feedback yang menyenangkan).
- **RHYTHM: 2** (Kurikulum terstruktur 10 Level x 10 Stage = 100 Stage; antrean perbaikan soal otomatis `ulang_soal_salah`).
- **MOTION: 1** (Respons visual cepat dan taktil pada klik kartu, slider pose jari, dan flip flashcards tanpa animasi lambat yang menghambat belajar).

---

## 3. Color Palette & Purpose
| Token | Hex | Rasio Kontras | Tujuan Desain |
| :--- | :--- | :--- | :--- |
| `BG_DARK` | `#0B0F19` | Dasar kanvas | Menghindari kelelahan mata (*dark mode for readability*) |
| `BG_CARD` | `#1E293B` | Latar kartu modul | Memisahkan blok materi dari latar belakang utama |
| `BG_CARD_LIGHT` | `#334155` | Hover & kontrol aktif | Memberikan umpan balik visual saat tombol diarahkan kursor |
| `ACCENT_GREEN` | `#10B981` | 6.8:1 terhadap gelap | Aksen primer Duolingo (kelulusan stage, tombol aksi utama) |
| `ACCENT_GOLD` | `#F59E0B` | 5.2:1 terhadap gelap | Indikator reward koin dan piala peringkat |
| `ACCENT_FLAME` | `#FF6B00` | 4.8:1 terhadap gelap | Indikator streak konsistensi belajar harian |
| `ACCENT_BLUE` | `#38BDF8` | 7.1:1 terhadap gelap | Indikator experience point (XP) dan tombol navigasi |
| `ACCENT_RED` | `#EF4444` | 4.6:1 terhadap gelap | Indikator nyawa tersisa dan peringatan kesalahan |
| `TEXT_MAIN` | `#F8FAFC` | 13.5:1 terhadap gelap | Teks konten utama (memenuhi WCAG AAA) |
| `TEXT_MUTED` | `#94A3B8` | 4.9:1 terhadap gelap | Teks petunjuk dan sub-judul sekunder (memenuhi WCAG AA) |

---

## 4. Typography System
- **Family**: Helvetica / Arial / TkDefaultFont (Native Cross-Platform System Font).
- **Heading 1**: 18px Bold (Judul modul & peta kurikulum).
- **Heading 2**: 14px Bold (Judul stage, dialog modal, nama pengguna).
- **Body Text**: 10-11px Regular/Bold (Pertanyaan kuis, deskripsi isyarat tangan).
- **Caption / Subtitle**: 8-9px Regular (Keterangan status, waktu, NIM).

---

## 5. Anti-Slop Safeguards
- **Tanpa Em Dash (`—`)**: Seluruh teks menggunakan koma, tanda hubung (`-`), atau titik dua (`:`) sesuai aturan R-02.
- **Tanpa Klaim Palsu**: Tidak ada statistik palsu (*10K+ users*, *99.9% uptime*); semua data XP, koin, dan peringkat berasal dari akun nyata siswa di perangkat lokal (R-17, R-36, R-38).
- **Tanpa Komponen Hantu**: Semua tombol, link navigasi, dan kontrol simulator memiliki fungsi nyata dan handler event yang beroperasi (R-26).
- **Virtual Hand 2D**: Menggunakan render kanvas poligon dan garis vektor asli, bukan gambar AI generik placeholder (R-23, R-31).
