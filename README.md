# 🖐️ DuoBasindo - Platform Edukasi Bahasa Isyarat Indonesia (BISINDO)

> **Proyek Akhir UAS Pemrograman Dasar (DASPRO)**  
> **Universitas Pendidikan Indonesia (UPI) Kampus Cibiru**

---

## 👥 Tim Pengembang
* **Ketua Tim:** Bayu Ajie Julian (NIM 2601877)
* **Anggota:**
  1. M. Shiddiq Ar Rasyid (NIM 2608515)
  2. Rafly Romadoni
  3. Nabil Abinaya Sunarya (NIM 2604023)
  4. Kaysa Sorayya Elfaiza (NIM 2605823)

---

## 🎯 Ringkasan Proyek
**DuoBasindo** adalah platform gamifikasi edukasi Bahasa Isyarat Indonesia (BISINDO) yang dibangun **100% menggunakan Python Standard Library** tanpa pustaka eksternal (bebas MediaPipe / OpenCV / Scikit-learn), sehingga sepenuhnya mematuhi batasan silabus mata kuliah Pemrograman Dasar.

### ✨ Fitur Unggulan
1. **Virtual Hand Pose Simulator (Tkinter Canvas 2D Vector):**
   * Menggambar telapak dan segmen jari secara matematis berbasis koordinat kanvas 2D.
   * Mesin pencocokan berbasis aturan (*Rule-Based Pattern Matching*) memverifikasi konfigurasi pose jari (1/2 tangan, telunjuk, jempol, kontak) terhadap basis data `POSE_RULES`.
2. **Kurikulum Terstruktur (10 Level $\times$ 10 Stage = 100 Stage):**
   * Dari Alfabet A–Z, Angka, Salam, Keluarga, Aktivitas, Makanan, Waktu, Tempat, Emosi, hingga Percakapan.
   * Model pembelajaran 2 tahap: **Tahap A (Materi)** $\rightarrow$ **Tahap B (Guided Practice dengan antrean remedial otomatis)**.
3. **Fingerspelling Tantangan Nama Sendiri:**
   * Di Stage 1.10 siswa ditantang mengeja nama mereka sendiri menggunakan simulator isyarat.
4. **Ekosistem Gamifikasi Duolingo:**
   * Nyawa (💖), Koin (🪙), Toko Daya (*Shop Power-Ups*), Flashcards kosakata interaktif, Papan Peringkat (*Leaderboard*), Pencapaian (*Achievements*), dan Ujian Akhir dengan Sertifikat Digital.

---

## 🚀 Cara Menjalankan
Aplikasi ini tidak memerlukan instalasi `pip` tambahan! Cukup pastikan Python 3 sudah terpasang.

### Jalankan Melalui File Batch:
Klik dua kali berkas:
```
run_duolingo.bat
```

### Jalankan Melalui Terminal / Command Prompt:
```bash
python app_duolingo.py
```

---

## 📁 Struktur Berkas Proyek
* `app_duolingo.py`: Aplikasi utama GUI Tkinter, sistem gamifikasi, dan Virtual Hand Canvas Renderer.
* `duo_data.py`: Basis data kurikulum 100 stage, aturan `POSE_RULES`, dan manajemen data pengguna JSON.
* `run_duolingo.bat`: Skrip peluncur cepat satu-klik.
* `data/duo_user.json`: File status progres pengguna, XP, koin, dan nyawa.
* `data/duo_leaderboard.json`: File penyimpanan peringkat leaderboard.
* `generate_formal_proposal.py`: Skrip pembuat proposal PDF akademik resmi.
* `generate_pdf.py`: Skrip pembuat PDF slide presentasi.
* `PROPOSAL_UAS_DASPRO_DUOBASINDO_ACC.pdf`: Dokumen proposal resmi siap ditandatangani dosen.
* `Proposal_DuoBasindo_UAS_DASPRO.pdf`: Slide materi presentasi dan tanya jawab.
