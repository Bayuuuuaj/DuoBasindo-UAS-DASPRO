import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class FormalAcademicCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(FormalAcademicCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_decorations(num_pages)
            super(FormalAcademicCanvas, self).showPage()
        super(FormalAcademicCanvas, self).save()

    def draw_decorations(self, page_count):
        self.saveState()
        # Cover page (page 1): no running header/footer
        if self._pageNumber > 1:
            # Running Header
            self.setFont("Helvetica-Bold", 7.5)
            self.setFillColor(colors.HexColor("#1E293B"))
            self.drawString(54, 804, "UNIVERSITAS PENDIDIKAN INDONESIA KAMPUS CIBIRU")
            self.setFont("Helvetica", 7.5)
            self.setFillColor(colors.HexColor("#64748B"))
            self.drawRightString(541, 804, "PROPOSAL PROYEK AKHIR UAS PEMROGRAMAN DASAR")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.6)
            self.line(54, 798, 541, 798)

            # Running Footer
            self.setFont("Helvetica", 8)
            self.drawString(54, 35, "DuoBasindo • Tim Pengembang (Ketua: Bayu Ajie Julian - NIM 2601877)")
            self.drawRightString(541, 35, f"Halaman {self._pageNumber} dari {page_count}")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.6)
            self.line(54, 45, 541, 45)

        self.restoreState()

def create_formal_proposal(filename):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    c_navy = colors.HexColor("#0F172A")
    c_blue = colors.HexColor("#0369A1")
    c_green = colors.HexColor("#15803D")
    c_dark = colors.HexColor("#1E293B")
    c_text = colors.HexColor("#334155")

    # Typography
    cover_title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=22,
        textColor=c_navy,
        alignment=1 # Center
    )

    cover_subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14.5,
        textColor=c_blue,
        alignment=1 # Center
    )

    chapter_style = ParagraphStyle(
        'ChapterHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=c_navy,
        spaceBefore=12,
        spaceAfter=5,
        keepWithNext=True
    )

    subchapter_style = ParagraphStyle(
        'SubChapterHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13.5,
        textColor=c_blue,
        spaceBefore=8,
        spaceAfter=3,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyAcademic',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        textColor=c_text,
        alignment=4, # Justify
        spaceAfter=4
    )

    bullet_style = ParagraphStyle(
        'BulletAcademic',
        parent=body_style,
        leftIndent=14,
        firstLineIndent=-9,
        alignment=4,
        spaceAfter=2.5
    )

    table_th = ParagraphStyle(
        'THeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=11,
        textColor=colors.white,
        alignment=1 # Center
    )

    table_td = ParagraphStyle(
        'TData',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=10.5,
        textColor=c_dark
    )

    table_td_bold = ParagraphStyle(
        'TDataB',
        parent=table_td,
        fontName='Helvetica-Bold'
    )

    story = []

    # =========================================================================
    # HALAMAN 1: COVER FORMAL PROPOSAL AKADEMIK
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>PROPOSAL PROYEK AKHIR SEMESTER (UAS)</b>", ParagraphStyle('CoverDocType', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=12, leading=16, textColor=c_green, alignment=1, spaceAfter=4)))
    story.append(Paragraph("MATA KULIAH PEMROGRAMAN DASAR", ParagraphStyle('CoverCourse', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=13, leading=17, textColor=c_navy, alignment=1, spaceAfter=14)))
    
    story.append(HRFlowable(width="60%", thickness=2, color=c_blue, spaceBefore=0, spaceAfter=16, hAlign='CENTER'))

    story.append(Paragraph("<b>PENGEMBANGAN PLATFORM GAMIFIKASI INTERAKTIF PEMBELAJARAN BAHASA ISYARAT INDONESIA (DUOBASINDO) BERBASIS LOGIKA ALGORITMA DAN GUI PURE PYTHON</b>", cover_title_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<i>Penerapan 100% Standard Library Python: Struktur Data Kompleks, Rekonstruksi Pola Isyarat Interaktif, Antrean Soal Adaptif, dan Persistensi Berkas JSON</i>", cover_subtitle_style))

    story.append(Spacer(1, 18))

    # Box Identitas Pengembang Mahasiswa & Kampus
    submission_box = [
        [Paragraph("<b>Perguruan Tinggi:</b>", table_td_bold), Paragraph("<b>Universitas Pendidikan Indonesia (UPI) Kampus Cibiru</b>", table_td)],
        [Paragraph("<b>Mata Kuliah:</b>", table_td_bold), Paragraph("Pemrograman Dasar (DASPRO)", table_td)],
        [Paragraph("<b>Ketua Tim:</b>", table_td_bold), Paragraph("<b>Bayu Ajie Julian</b> (NIM. 2601877)", table_td)],
        [Paragraph("<b>Anggota Tim:</b>", table_td_bold), Paragraph(
            "1. <b>M. Shiddiq Ar Rasyid</b> (NIM. 2608515)<br/>"
            "2. <b>Rafly Romadoni</b><br/>"
            "3. <b>Nabil Abinaya Sunarya</b> (NIM. 2604023)<br/>"
            "4. <b>Kaysa Sorayya Elfaiza</b> (NIM. 2605823)",
            table_td
        )],
        [Paragraph("<b>Dosen Pengampu:</b>", table_td_bold), Paragraph("Dosen Pengampu Mata Kuliah Pemrograman Dasar", table_td)],
        [Paragraph("<b>Status Dokumen:</b>", table_td_bold), Paragraph("<b>Pengajuan Persetujuan (ACC) Proposal Proyek Akhir</b>", table_td)]
    ]
    t_submit = Table(submission_box, colWidths=[120, 280])
    t_submit.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (0,0), (-1,-1), 9),
        ('RIGHTPADDING', (0,0), (-1,-1), 9),
    ]))
    story.append(t_submit)

    story.append(Spacer(1, 28))
    story.append(Paragraph("<b>UNIVERSITAS PENDIDIKAN INDONESIA</b>", ParagraphStyle('Univ1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, leading=15, textColor=c_navy, alignment=1)))
    story.append(Paragraph("<b>KAMPUS UPI DI CIBIRU — BANDUNG</b>", ParagraphStyle('Univ2', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.5, leading=13.5, textColor=c_blue, alignment=1)))
    story.append(Paragraph("Tahun Akademik 2025 / 2026", ParagraphStyle('Univ3', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=12, textColor=c_text, alignment=1)))

    story.append(PageBreak())

    # =========================================================================
    # BAB I: PENDAHULUAN
    # =========================================================================
    story.append(Paragraph("BAB I. PENDAHULUAN", chapter_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=0, spaceAfter=8))

    story.append(Paragraph("1.1 Latar Belakang Masalah & Urgensi", subchapter_style))
    story.append(Paragraph(
        "Bahasa Isyarat Indonesia (BISINDO) merupakan media komunikasi fundamental yang digunakan oleh jutaan kawan Tuli di Indonesia. "
        "Namun, masyarakat dengar umumnya tidak memiliki pemahaman isyarat dasar akibat ketiadaan sarana belajar yang interaktif dan menyenangkan. "
        "Media belajar konvensional seperti buku teks statis dan video satu arah memiliki kelemahan utama: tidak adanya evaluasi interaktif, "
        "tidak adanya tahapan berjenjang, dan rendahnya motivasi belajar yang berujung pada kejenuhan (*burnout*).",
        body_style
    ))
    story.append(Paragraph(
        "Untuk menjawab tantangan tersebut dalam kerangka mata kuliah <b>Pemrograman Dasar (DASPRO)</b>, tim mahasiswa dari <b>UPI Kampus Cibiru</b> "
        "merancang <b>DuoBasindo</b>, sebuah platform desktop gamifikasi pembelajaran BISINDO berbasis <b>Pure Python 100% Standard Library</b>. "
        "Aplikasi ini secara khusus <b>tidak menggunakan library black-box AI (Computer Vision / Machine Learning)</b> melainkan berfokus penuh pada "
        "<b>penerapan logika algoritma dasar, struktur data murni, manipulasi string, modularitas fungsi, persistensi berkas JSON, dan antarmuka GUI Tkinter Canvas</b>.",
        body_style
    ))

    story.append(Paragraph("1.2 Rumusan Masalah", subchapter_style))
    story.append(Paragraph("1. Bagaimana merancang kurikulum belajar bahasa isyarat terstruktur (10 Level x 10 Stage = 100 Stage) dengan logika evaluasi bertahap ala Duolingo?", bullet_style))
    story.append(Paragraph("2. Bagaimana mengimplementasikan simulator konfigurasi isyarat tangan interaktif (Virtual Hand Pose Builder) menggunakan logika percabangan kondisional murni tanpa library AI?", bullet_style))
    story.append(Paragraph("3. Bagaimana mengintegrasikan seluruh silabus Pemrograman Dasar (Struktur Data, Loop, Branching, Queue, File I/O JSON, dan OOP) ke dalam satu sistem desktop yang stabil dan portabel?", bullet_style))

    story.append(Paragraph("1.3 Tujuan Proyek", subchapter_style))
    story.append(Paragraph("1. Membangun aplikasi desktop edukasi BISINDO gamifikasi interaktif dengan <b>10 Level Master dan 100 Stage Terstruktur</b>.", bullet_style))
    story.append(Paragraph("2. Menerapkan 100% kompetensi silabus UAS Pemrograman Dasar tanpa ketergantungan library luar yang belum diajarkan di semester awal.", bullet_style))
    story.append(Paragraph("3. Menyediakan modul simulator isyarat interaktif, kuis adaptif, flashcards progresif, toko in-game, dan sertifikat kelulusan digital berbasis file JSON.", bullet_style))

    # =========================================================================
    # BAB II: LANDASAN TEORI & PEMETAAN DASPRO
    # =========================================================================
    story.append(Paragraph("BAB II. LANDASAN TEORI & PEMETAAN SILABUS DASPRO", chapter_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=0, spaceAfter=8))

    story.append(Paragraph("2.1 Konsep Logika Algoritma Pembelajaran (Non-AI / Rule-Based)", subchapter_style))
    story.append(Paragraph(
        "DuoBasindo menggantikan ketergantungan AI dengan **Algoritma Pencocokan Pola Berbasis Aturan (Rule-Based Pattern Matching)** dan **Simulator Visual Tkinter Canvas** buatan sendiri:",
        body_style
    ))
    story.append(Paragraph("• <b>Simulator Rekonstruksi Isyarat (Hand Pose Builder):</b> Pengguna menyusun parameter bentuk tangan (status ekstensi tiap jari: Lurus/Tekuk/Kepal, orientasi telapak tangan, dan kontak sentuh dua tangan). Logika program memvalidasi konfigurasi menggunakan percabangan kondisional if-elif-else bersarang.", bullet_style))
    story.append(Paragraph("• <b>Algoritma Antrean Soal Adaptif (Queue Spaced Repetition):</b> Menerapkan struktur data antrean berbasis List di mana soal yang salah dijawab otomatis di-requeue ke antrean paling belakang (`ulang_soal_salah`) hingga tuntas dijawab dengan benar.", bullet_style))
    story.append(Paragraph("• <b>Fingerspelling Time Attack:</b> Evaluasi eja kata dan nama sendiri secara sekuensial karakter demi karakter berbasis string slicing dan penanganan waktu event loop GUI.", bullet_style))

    story.append(Paragraph("2.2 Tabel Pemetaan Silabus Mata Kuliah Pemrograman Dasar ke Kode", subchapter_style))
    t_daspro_data = [
        [Paragraph("Kompetensi Silabus DASPRO", table_th), Paragraph("Penerapan Nyata dalam Program DuoBasindo", table_th), Paragraph("Rujukan Kode & File", table_th)],
        [Paragraph("<b>1. Tipe Data & Variabel</b>", table_td), Paragraph("Pengelolaan integer (XP, koin, nyawa, stage_num), float (progress bar, rasio skor), string (stage_id, title), dan boolean.", table_td), Paragraph("duo_data.py<br/>app_duolingo.py", table_td)],
        [Paragraph("<b>2. Struktur Data Dict</b>", table_td), Paragraph("Nested Dictionary database 26 alfabet (ALL_LETTERS), 53 kosakata tematik (VOCAB_DATA), data toko, dan profil pemain.", table_td), Paragraph("duo_data.py (L23-760)", table_td)],
        [Paragraph("<b>3. Struktur Data List & Queue</b>", table_td), Paragraph("Antrean dinamis pertanyaan kuis (session_questions) dengan algoritma pengulangan soal salah di akhir antrean list.", table_td), Paragraph("duo_data.py<br/>app_duolingo.py", table_td)],
        [Paragraph("<b>4. Struktur Data Set</b>", table_td), Paragraph("Pencarian instan O(1) status stage selesai (completed_stages) dan klaim pencapaian tanpa perulangan linier.", table_td), Paragraph("duo_data.py (L1019)", table_td)],
        [Paragraph("<b>5. Percabangan (if-elif-else)</b>", table_td), Paragraph("Evaluasi kebenaran kuis, validasi konfigurasi jari tangan 1-tangan vs 2-tangan, verifikasi saldo koin, dan logika nyawa.", table_td), Paragraph("app_duolingo.py<br/>duo_data.py", table_td)],
        [Paragraph("<b>6. Perulangan (for & while)</b>", table_td), Paragraph("Iterasi 100 stage, rendering tombol dinamis di GUI, loop validasi karakter fingerspelling, dan timer sesi.", table_td), Paragraph("app_duolingo.py<br/>duo_data.py", table_td)],
        [Paragraph("<b>7. Fungsi Modular & Lambda</b>", table_td), Paragraph("Fungsi modular buat_sesi_soal(), get_stages_for_level(), event listener GUI, dan lambda sorting papan peringkat.", table_td), Paragraph("duo_data.py<br/>app_duolingo.py", table_td)],
        [Paragraph("<b>8. Manipulasi String & Slicing</b>", table_td), Paragraph("Dekomposisi string nama pengguna menjadi list karakter (list(name.upper())) pada stage fingerspelling eja nama sendiri.", table_td), Paragraph("app_duolingo.py", table_td)],
        [Paragraph("<b>9. File I/O & Serialisasi JSON</b>", table_td), Paragraph("Operasi berkas disk lokal permanen: load_user() dan save_user() menggunakan open(), json.dump(), dan json.load().", table_td), Paragraph("duo_data.py (L876-906)", table_td)],
        [Paragraph("<b>10. Exception Handling</b>", table_td), Paragraph("Blok try-except untuk mencegah crash saat pembacaan file JSON korup, berkas tidak ditemukan, atau thread audio.", table_td), Paragraph("app_duolingo.py<br/>duo_data.py", table_td)],
        [Paragraph("<b>11. Konsep OOP (Class)</b>", table_td), Paragraph("Modularitas 2 Class utama: DuoDataManager (data & file I/O) dan DuoBisindoApp (antarmuka visual & event loop).", table_td), Paragraph("duo_data.py<br/>app_duolingo.py", table_td)],
        [Paragraph("<b>12. Algoritma Sorting Logika</b>", table_td), Paragraph("Algoritma pengurutan ranking leaderboard dan pengurutan nomor stage level menggunakan sorted(..., key=lambda).", table_td), Paragraph("duo_data.py (L925-935)", table_td)]
    ]

    t_daspro = Table(t_daspro_data, colWidths=[110, 260, 117])
    t_daspro.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_navy),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_daspro)

    story.append(PageBreak())

    # =========================================================================
    # BAB III: PERANCANGAN SISTEM & TECH STACK
    # =========================================================================
    story.append(Paragraph("BAB III. PERANCANGAN SISTEM & TECH STACK PURE PYTHON", chapter_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=0, spaceAfter=8))

    story.append(Paragraph("3.1 Rasionalisasi Tech Stack 100% Standard Library Python", subchapter_style))
    story.append(Paragraph(
        "Untuk mematuhi batasan mata kuliah Pemrograman Dasar, DuoBasindo hanya mengandalkan pustaka standar resmi Python:",
        body_style
    ))

    t_stack_data = [
        [Paragraph("Komponen Sistem", table_th), Paragraph("Teknologi yang Digunakan", table_th), Paragraph("Justifikasi Akademik Pemrograman Dasar", table_th)],
        [Paragraph("<b>Bahasa Pemrograman</b>", table_td_bold), Paragraph("Python 3.11", table_td), Paragraph("Bahasa resmi silabus DASPRO; mengasah logika algoritma terstruktur.", table_td)],
        [Paragraph("<b>Antarmuka Grafis (GUI)</b>", table_td_bold), Paragraph("Tkinter & ttk (Native Python)", table_td), Paragraph("GUI resmi standard library Python; ringan, responsif, tanpa dependensi eksternal.", table_td)],
        [Paragraph("<b>Visual Geometri Isyarat</b>", table_td_bold), Paragraph("Tkinter Canvas 2D", table_td), Paragraph("Menggambar diagram sendi tangan dan vektor kontak menggunakan koordinat matematika garis & lingkaran.", table_td)],
        [Paragraph("<b>Penyimpanan Data</b>", table_td_bold), Paragraph("File I/O & Modul JSON", table_td), Paragraph("Penerapan materi pembacaan dan penulisan berkas permanen (open, dump, load).", table_td)],
        [Paragraph("<b>Audio Umpan Balik</b>", table_td_bold), Paragraph("Python Native winsound", table_td), Paragraph("Menghasilkan sintesis nada frekuensi Hertz untuk umpan balik benar/salah secara multi-threaded.", table_td)]
    ]
    t_stack = Table(t_stack_data, colWidths=[110, 140, 237])
    t_stack.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_navy),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_stack)
    story.append(Spacer(1, 8))

    story.append(Paragraph("3.2 Kurikulum Master 10 Level x 10 Stage (100 Stage Terstruktur)", subchapter_style))
    kurikulum_ringkas = [
        [Paragraph("Tingkat Level", table_th), Paragraph("Judul Level & Topik Isyarat", table_th), Paragraph("Aktivitas Pembelajaran & Evaluasi Interaktif", table_th)],
        [Paragraph("<b>Level 1</b>", table_td_bold), Paragraph("Alfabet BISINDO (A-Z)", table_td), Paragraph("Pengenalan 26 huruf (1 & 2 tangan), tebak visual, eja nama pendek, dan tantangan eja nama sendiri.", table_td)],
        [Paragraph("<b>Level 2</b>", table_td_bold), Paragraph("Angka dan Bilangan", table_td), Paragraph("Angka 1-100, puluhan, ratusan, usia, uang/harga, dan kuis hitung matematika isyarat.", table_td)],
        [Paragraph("<b>Level 3</b>", table_td_bold), Paragraph("Salam & Perkenalan", table_td), Paragraph("Sapaan waktu (pagi/siang/malam), terima kasih, maaf, asal daerah, dan simulasi dialog perkenalan.", table_td)],
        [Paragraph("<b>Level 4</b>", table_td_bold), Paragraph("Keluarga & Relasi", table_td), Paragraph("Keluarga inti, keluarga besar, tetangga, profesi pekerjaan, dan rekonstruksi silsilah keluarga.", table_td)],
        [Paragraph("<b>Level 5</b>", table_td_bold), Paragraph("Aktivitas Sehari-hari", table_td), Paragraph("Kata kerja umum (makan, tidur, belajar, kerja) dan susunan kalimat rutinitas harian S+P.", table_td)],
        [Paragraph("<b>Level 6</b>", table_td_bold), Paragraph("Makanan & Minuman", table_td), Paragraph("Makanan pokok, lauk, rasa (manis/pedas), preferensi selera, dan simulasi pemesanan restoran.", table_td)],
        [Paragraph("<b>Level 7</b>", table_td_bold), Paragraph("Waktu, Hari & Cuaca", table_td), Paragraph("Nama hari, bulan, jam, konsep waktu kemarin/besok, cuaca, dan logika janji temu.", table_td)],
        [Paragraph("<b>Level 8</b>", table_td_bold), Paragraph("Tempat & Transportasi", table_td), Paragraph("Fasilitas publik, arah navigasi (kiri/kanan), kendaraan, darurat, dan simulasi rute kota.", table_td)],
        [Paragraph("<b>Level 9</b>", table_td_bold), Paragraph("Perasaan & Ekspresi", table_td), Paragraph("Emosi dasar, tata bahasa ekspresi wajah (non-manual markers), dan intensitas rasa.", table_td)],
        [Paragraph("<b>Level 10</b>", table_td_bold), Paragraph("Percakapan Utuh & Sertifikasi", table_td), Paragraph("Dialog cepat di tempat umum, cerita pengalaman, dan <b>Sertifikat Digital Kelulusan</b>.", table_td)]
    ]
    t_kuri = Table(kurikulum_ringkas, colWidths=[65, 140, 282])
    t_kuri.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_navy),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_kuri)

    story.append(PageBreak())

    # =========================================================================
    # BAB IV: METODOLOGI PEDAGOGI & FITUR GAMIFIKASI
    # =========================================================================
    story.append(Paragraph("BAB IV. ALUR PEDAGOGI & EKOSISTEM GAMIFIKASI", chapter_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=0, spaceAfter=8))

    story.append(Paragraph("4.1 Metodologi Duolingo: Materi Pengenalan & Latihan Terbimbing", subchapter_style))
    story.append(Paragraph(
        "DuoBasindo menerapkan filosofi pembelajaran bertahap asli Duolingo untuk mencegah kejenuhan:",
        body_style
    ))
    story.append(Paragraph("1. <b>Tahap A (Materi Pengenalan Isyarat Baru):</b> Mengenalkan 2-3 isyarat baru per sesi. Menampilkan deskripsi visual, posisi jari, kategori tangan (1 atau 2 tangan), dan tips kontak fisik. <i>Berlangsung tanpa batas waktu, tanpa pengurangan nyawa, dan bebas tekanan.</i>", bullet_style))
    story.append(Paragraph("2. <b>Tahap B (Latihan Terbimbing / Guided Practice):</b> Kuis pilihan ganda, tebak gerakan, dan rekonstruksi isyarat dengan bilah progres. Dilengkapi sistem pengulangan soal salah di mana soal yang keliru otomatis dimasukkan ke antrean paling belakang (`ulang_soal_salah`).", bullet_style))

    story.append(Paragraph("4.2 Spesifikasi Fitur Gamifikasi", subchapter_style))
    gami_spec = [
        [Paragraph("Pilar Gamifikasi", table_th), Paragraph("Mekanisme & Logika Pemrograman", table_th), Paragraph("Tujuan & Output Pengguna", table_th)],
        [Paragraph("<b>Streak Harian (Api)</b>", table_td_bold), Paragraph("Komparasi tanggal (datetime.date.today()) dengan last_active. Reset jika selisih > 1 hari.", table_td), Paragraph("Menumbuhkan kedisiplinan dan retensi belajar harian.", table_td)],
        [Paragraph("<b>Sistem Koin & XP</b>", table_td_bold), Paragraph("Pertambahan nilai variabel int self.user['coins'] & ['xp'] saat berhasil menyelesaikan stage.", table_td), Paragraph("Umpan balik instan dan modal transaksi di toko in-game.", table_td)],
        [Paragraph("<b>Toko Power-Up</b>", table_td_bold), Paragraph("Daftar belanja 5 item: Super Hint, Ekstra Waktu (+15s), Double Reward (2x), Streak Freeze, dan Extra Life.", table_td), Paragraph("Pengambilan keputusan taktis dalam mengelola resource koin.", table_td)],
        [Paragraph("<b>Flashcards Progresif</b>", table_td_bold), Paragraph("Hanya menampilkan kartu isyarat yang stage-nya telah dituntaskan pemain (unlocked cards).", table_td), Paragraph("Sarana ulasan mandiri tanpa batas waktu.", table_td)],
        [Paragraph("<b>Leaderboard Liga</b>", table_td_bold), Paragraph("Sorting dinamis list dictionary berisi nama pemain dan bot berdasarkan akumulasi nilai XP.", table_td), Paragraph("Membangun atmosfer kompetisi positif.", table_td)],
        [Paragraph("<b>10 Pencapaian</b>", table_td_bold), Paragraph("Pemeriksaan berkala kondisi statistik (check_achievements()) berhadiah koin saat diklaim.", table_td), Paragraph("Penghargaan terhadap pencapaian jangka panjang pemain.", table_td)],
        [Paragraph("<b>Sertifikat Kelulusan</b>", table_td_bold), Paragraph("Penerbitan modal sertifikat digital resmi secara otomatis saat lulus Stage 10.10.", table_td), Paragraph("Apresiasi kelulusan akbar kurikulum 100 stage DuoBasindo.", table_td)]
    ]
    t_gami_spec = Table(gami_spec, colWidths=[110, 220, 157])
    t_gami_spec.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_navy),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_gami_spec)

    # =========================================================================
    # BAB V: JUSTIFIKASI PERSETUJUAN (ACC) PROPOSAL
    # =========================================================================
    story.append(Paragraph("BAB V. JUSTIFIKASI KELAYAKAN & LEMBAR PENGESAHAN (ACC)", chapter_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_navy, spaceBefore=0, spaceAfter=8))

    story.append(Paragraph("5.1 Justifikasi Mengapa Proyek Ini Layak Di-ACC untuk UAS DASPRO", subchapter_style))
    story.append(Paragraph(
        "Berikut adalah 5 alasan utama mengapa proposal proyek DuoBasindo sangat layak untuk disetujui (ACC):",
        body_style
    ))
    story.append(Paragraph("1. <b>Bebas dari Pustaka Black-Box AI:</b> Proyek ini 100% menggunakan kode yang ditulis dan dipahami mahasiswa sendiri, tanpa library AI/CV seperti MediaPipe/Scikit-Learn yang belum diajarkan di semester awal.", bullet_style))
    story.append(Paragraph("2. <b>Implementasi Silabus Paling Lengkap:</b> Memenuhi seluruh silabus perkuliahan: tipe data primitif, struktur data koleksi (Nested Dict, List, Set, Tuple), algoritma antrean, kontrol alur, manipulasi string, modularitas fungsi, persistensi berkas JSON, dan OOP.", bullet_style))
    story.append(Paragraph("3. <b>100% Portabel & Bebas Dependensi Eksternal:</b> Berjalan mulus di komputer manapun dengan instalasi standar Python bawaan tanpa memerlukan pip install paket berat.", bullet_style))
    story.append(Paragraph("4. <b>Prototype Terverifikasi (Bukan Sekadar Wacana):</b> Seluruh 10 level, 100 stage, modul antarmuka GUI, dan sistem koin telah divalidasi dan lolos pengujian otomatis.", bullet_style))
    story.append(Paragraph("5. <b>Berdampak Sosial Nyata:</b> Membantu peningkatan literasi bahasa isyarat BISINDO di kalangan masyarakat dengar secara interaktif dan inklusif.", bullet_style))

    story.append(Spacer(1, 8))
    story.append(Paragraph("5.2 Lembar Pengesahan Persetujuan (ACC) Dosen Penguji", subchapter_style))
    story.append(Paragraph(
        "Setelah meninjau kesesuaian silabus, arsitektur logika murni Python, dan justifikasi akademik di atas, "
        "dosen pengampu menyatakan proposal proyek akhir ini: <b>DISETUJUI / ACC</b> untuk dilanjutkan pada UAS Pemrograman Dasar.",
        body_style
    ))
    story.append(Spacer(1, 14))

    # Tanda tangan
    sign_table_data = [
        [Paragraph("Mengetahui & Menyetujui (ACC),<br/><b>Dosen Pengampu Mata Kuliah</b>", ParagraphStyle('Sign1', parent=table_td, alignment=1)),
         Paragraph("Bandung, .................... 2026<br/><b>Ketua Tim Pengembang</b>", ParagraphStyle('Sign2', parent=table_td, alignment=1))],
        [Spacer(1, 38), Spacer(1, 38)],
        [Paragraph("<b>( .............................................................. )</b><br/>NIP/NIDN. ....................................................", ParagraphStyle('Sign3', parent=table_td, alignment=1)),
         Paragraph("<b>Bayu Ajie Julian</b><br/>NIM. 2601877", ParagraphStyle('Sign4', parent=table_td, alignment=1))]
    ]
    t_sign = Table(sign_table_data, colWidths=[240, 247])
    t_sign.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_sign)

    doc.build(story, canvasmaker=FormalAcademicCanvas)
    print(f"[OK] Berhasil menghasilkan Proposal Akademik ACC Pure Python: {filename}")

if __name__ == '__main__':
    target = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'PROPOSAL_UAS_DASPRO_DUOBASINDO_ACC.pdf'))
    create_formal_proposal(target)
    # Coba juga update nama lama jika tidak sedang dibuka user
    try:
        old_target = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'PROPOSAL_PROYEK_UAS_DASPRO_DUOBASINDO.pdf'))
        import shutil
        shutil.copyfile(target, old_target)
    except Exception:
        pass
