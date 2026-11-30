import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        
        # Header (pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 800, "DuoBasindo — Proposal & Bahan Presentasi UAS Pemrograman Dasar")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 794, 541, 794)
            
        # Footer
        footer_text = f"Halaman {self._pageNumber} dari {page_count}"
        self.drawRightString(541, 35, footer_text)
        self.drawString(54, 35, "UAS DASPRO 2026 • Pure Python + MediaPipe + AI Computer Vision")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 47, 541, 47)
        self.restoreState()

def build_pdf(filename):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    
    # Custom styles
    c_primary = colors.HexColor("#0F172A")
    c_accent = colors.HexColor("#16A34A")
    c_blue = colors.HexColor("#0284C7")
    c_dark = colors.HexColor("#1E293B")
    c_text = colors.HexColor("#334155")
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=c_primary,
        alignment=0, # Left
        spaceAfter=4
    )
    
    tagline_style = ParagraphStyle(
        'DocTagline',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=c_accent,
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=19,
        textColor=c_primary,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=c_blue,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=c_text,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=body_style,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=3
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#1E293B")
    )

    table_header = ParagraphStyle(
        'TH',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.white,
        alignment=1 # Center
    )

    table_cell = ParagraphStyle(
        'TC',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=c_dark
    )

    table_cell_bold = ParagraphStyle(
        'TCB',
        parent=table_cell,
        fontName='Helvetica-Bold'
    )

    story = []

    # ==================== COVER / HEADER BANNER ====================
    badge_table = Table(
        [[Paragraph("<font color='#0284C7'><b>PROPOSAL PROYEK AKHIR & BAHAN PRESENTASI</b></font> • MATA KULIAH PEMROGRAMAN DASAR (DASPRO)", table_cell)]],
        colWidths=[487]
    )
    badge_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F0F9FF")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#BAE6FD")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(badge_table)
    story.append(Spacer(1, 10))

    story.append(Paragraph("DuoBasindo: Platform Gamifikasi Pembelajaran Bahasa Isyarat Indonesia (BISINDO)", title_style))
    story.append(Paragraph("<b>Media Pembelajaran Interaktif Berbasis Logika Algoritma & GUI Pure Python (100% Standard Library)</b>", tagline_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_accent, spaceBefore=0, spaceAfter=12))

    # Meta Info Card
    meta_data = [
        [Paragraph("<b>Perguruan Tinggi:</b>", table_cell_bold), Paragraph("Universitas Pendidikan Indonesia (UPI) Kampus Cibiru", table_cell),
         Paragraph("<b>Mata Kuliah:</b>", table_cell_bold), Paragraph("Pemrograman Dasar (DASPRO)", table_cell)],
        [Paragraph("<b>Ketua Tim:</b>", table_cell_bold), Paragraph("<b>Bayu Ajie Julian</b> (NIM. 2601877)", table_cell),
         Paragraph("<b>Anggota Tim:</b>", table_cell_bold), Paragraph("1. M. Shiddiq Ar Rasyid (2608515)<br/>2. Rafly Romadoni<br/>3. Nabil Abinaya Sunarya (2604023)<br/>4. Kaysa Sorayya Elfaiza (2605823)", table_cell)],
        [Paragraph("<b>Arsitektur Sistem:</b>", table_cell_bold), Paragraph("Pure Python 100% Standard Library (Tkinter + JSON + Rule Matching)", table_cell),
         Paragraph("<b>Kurikulum:</b>", table_cell_bold), Paragraph("10 Level Master x 10 Stage (100 Stage Total)", table_cell)]
    ]
    t_meta = Table(meta_data, colWidths=[90, 160, 80, 157])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('BOX', (0,0), (-1,-1), 0.75, colors.HexColor("#E2E8F0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 14))

    # ==================== 1. LATAR BELAKANG & TUJUAN ====================
    story.append(Paragraph("1. Latar Belakang & Urgensi Masalah", h1_style))
    story.append(Paragraph(
        "Bahasa Isyarat Indonesia (BISINDO) merupakan jembatan komunikasi utama bagi jutaan komunitas Tuli di Indonesia. "
        "Namun, masyarakat dengar umumnya mengalami kesulitan dalam mempelajari isyarat akibat keterbatasan media belajar yang ada saat ini:",
        body_style
    ))
    story.append(Paragraph("• <b>Keterbatasan Media Konvensional:</b> Buku bergambar dan video YouTube bersifat satu arah (<i>one-way</i>), tanpa kemampuan mendeteksi apakah posisi tangan dan kontak jari pembelajar sudah tepat.", bullet_style))
    story.append(Paragraph("• <b>Tingkat Kejenuhan Tinggi:</b> Belajar isyarat menuntut latihan motorik berulang (<i>spaced repetition</i>). Tanpa elemen tantangan dan reward terukur, pembelajar cenderung cepat bosan.", bullet_style))
    story.append(Paragraph("• <b>Solusi DuoBasindo:</b> Menghadirkan aplikasi desktop interaktif berbasis <b>Pure Python</b> yang mengintegrasikan Computer Vision real-time (MediaPipe) dengan pedagogi bertahap ala Duolingo (Materi &rarr; Kuis Terbimbing &rarr; Evaluasi Kamera Langsung), didukung ekosistem gamifikasi lengkap.", bullet_style))
    story.append(Spacer(1, 10))

    # ==================== 2. PEMETAAN SILABUS DASPRO ====================
    story.append(Paragraph("2. Pemetaan Konsep Pemrograman Dasar (DASPRO) dalam Kode", h1_style))
    story.append(Paragraph(
        "Seluruh silabus mata kuliah Pemrograman Dasar diimplementasikan secara terstruktur dan teruji di dalam kode program DuoBasindo:",
        body_style
    ))

    daspro_table_data = [
        [Paragraph("Konsep Materi DASPRO", table_header), Paragraph("Implementasi Nyata pada DuoBasindo", table_header), Paragraph("Letak File & Fungsi", table_header)],
        [Paragraph("<b>Tipe Data & Variabel</b>", table_cell), Paragraph("Penggunaan integer (XP, koin, nyawa), float (confidence AI, koordinat x/y), string (stage ID, nama), dan boolean status.", table_cell), Paragraph("duo_data.py<br/>app_duolingo.py", table_cell)],
        [Paragraph("<b>Struktur Data Dict</b>", table_cell), Paragraph("Database hierarkis 26 huruf (ALL_LETTERS), 53 kosakata tematik (VOCAB_DATA), dan dictionary profil pemain.", table_cell), Paragraph("duo_data.py (L23-700)", table_cell)],
        [Paragraph("<b>Struktur Data List & Tuple</b>", table_cell), Paragraph("Antrean pertanyaan (questions queue), tuple inisialisasi stage, dan list target huruf kamera.", table_cell), Paragraph("duo_data.py<br/>app_duolingo.py", table_cell)],
        [Paragraph("<b>Struktur Data Set</b>", table_cell), Paragraph("Himpunan completed_stages dan claimed_achievements untuk pencarian instan kompleksitas O(1).", table_cell), Paragraph("duo_data.py (L1019)", table_cell)],
        [Paragraph("<b>Percabangan (if-elif-else)</b>", table_cell), Paragraph("Validasi jawaban kuis, penentuan model 1-tangan vs 2-tangan, verifikasi saldo koin toko, dan kenaikan level.", table_cell), Paragraph("app_duolingo.py<br/>duo_engine.py", table_cell)],
        [Paragraph("<b>Perulangan (for & while)</b>", table_cell), Paragraph("Iterasi 100 stage, perulangan render UI grid tombol, loop pengekstraksian 21 titik sendi tangan, timer hitung mundur.", table_cell), Paragraph("app_duolingo.py<br/>duo_engine.py", table_cell)],
        [Paragraph("<b>Fungsi & Modularitas</b>", table_cell), Paragraph("Fungsi modular buat_sesi_soal(), get_stages_for_level(), fungsi callback event GUI, dan fungsi lambda pengurutan.", table_cell), Paragraph("duo_data.py<br/>app_duolingo.py", table_cell)],
        [Paragraph("<b>Manipulasi String & Slice</b>", table_cell), Paragraph("Pengejaan nama pengguna karakter demi karakter pada stage eja nama sendiri: list(name.upper()).", table_cell), Paragraph("app_duolingo.py (start_spell_own_name)", table_cell)],
        [Paragraph("<b>File I/O & Serialisasi JSON</b>", table_cell), Paragraph("Penyimpanan permanen progres pengguna dan papan peringkat menggunakan open(), json.dump(), dan json.load().", table_cell), Paragraph("duo_data.py (load_user, save_user)", table_cell)],
        [Paragraph("<b>Exception Handling</b>", table_cell), Paragraph("Blok try-except untuk mengantisipasi kegagalan buka file, port webcam sibuk, dan thread audio winsound.", table_cell), Paragraph("app_duolingo.py<br/>duo_data.py", table_cell)],
        [Paragraph("<b>OOP (Class & Object)</b>", table_cell), Paragraph("Enkapsulasi modul terpisah: DuoDataManager (data), BisindoRecognizer (AI), dan DuoBisindoApp (antarmuka GUI).", table_cell), Paragraph("duo_data.py, duo_engine.py, app_duolingo.py", table_cell)],
        [Paragraph("<b>Algoritma Pengurutan</b>", table_cell), Paragraph("Left-to-Right Hand Spatial Sorting: Mengurutkan kedua tangan berdasarkan sumbu X pergelangan tangan (wrist).", table_cell), Paragraph("duo_engine.py (normalize_landmarks)", table_cell)]
    ]

    t_daspro = Table(daspro_table_data, colWidths=[110, 260, 117])
    t_daspro.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_daspro)

    story.append(PageBreak())

    # ==================== 3. KURIKULUM 10 LEVEL MASTER ====================
    story.append(Paragraph("3. Master Kurikulum 10 Level x 10 Stage (100 Stage Terstruktur)", h1_style))
    story.append(Paragraph(
        "Kurikulum DuoBasindo dirancang bertahap dari pemula mutlak hingga percakapan bebas tingkat mahir:",
        body_style
    ))

    lvl_table_data = [
        [Paragraph("Level", table_header), Paragraph("Tema Kurikulum", table_header), Paragraph("Fokus Pembelajaran & Ujian Akhir Kamera", table_header), Paragraph("Jml Stage", table_header)],
        [Paragraph("<b>Level 1</b>", table_cell_bold), Paragraph("Alfabet BISINDO", table_cell), Paragraph("Huruf A-Z, ciri 1 & 2 tangan, tebak visual, eja nama pendek, dan ujian eja nama sendiri di kamera.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 2</b>", table_cell_bold), Paragraph("Angka & Bilangan", table_cell), Paragraph("Angka 1-100, jumlah benda, umur, uang/harga, dan ujian hitung matematika isyarat.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 3</b>", table_cell_bold), Paragraph("Salam & Perkenalan", table_cell), Paragraph("Sapaan halo/selamat pagi, terima kasih, maaf, nama/asal, dan simulasi dialog perkenalan.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 4</b>", table_cell_bold), Paragraph("Keluarga & Relasi", table_cell), Paragraph("Keluarga inti (ayah/ibu), keluarga besar, teman, profesi keluarga, dan ujian silsilah.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 5</b>", table_cell_bold), Paragraph("Aktivitas Harian", table_cell), Paragraph("Kata kerja umum (makan, tidur, mandi, belajar, kerja) dan ujian rutinitas harian di kamera.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 6</b>", table_cell_bold), Paragraph("Makanan & Minuman", table_cell), Paragraph("Makanan pokok, lauk, rasa (manis/pedas), preferensi suka/tidak, dan simulasi pesan makanan.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 7</b>", table_cell_bold), Paragraph("Waktu & Cuaca", table_cell), Paragraph("Nama hari, bulan, jam, kemarin/besok, cuaca, dan ujian konfirmasi janji temu.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 8</b>", table_cell_bold), Paragraph("Tempat & Transportasi", table_cell), Paragraph("Fasilitas umum, arah navigasi (kiri/kanan), kendaraan, darurat, dan ujian navigasi kota.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 9</b>", table_cell_bold), Paragraph("Perasaan & Ekspresi", table_cell), Paragraph("Emosi (senang/sedih), tata bahasa ekspresi wajah (non-manual markers), dan ujian ekspresi.", table_cell), Paragraph("10 Stage", table_cell)],
        [Paragraph("<b>Level 10</b>", table_cell_bold), Paragraph("Percakapan Utuh", table_cell), Paragraph("Dialog cepat di tempat umum, bercerita pengalaman, dan SERTIFIKAT KELULUSAN DIGITAL.", table_cell), Paragraph("10 Stage", table_cell)]
    ]

    t_lvl = Table(lvl_table_data, colWidths=[55, 115, 255, 62])
    t_lvl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_lvl)
    story.append(Spacer(1, 10))

    # ==================== 4. ALUR PEMBELAJARAN DUOLINGO ====================
    story.append(Paragraph("4. Metodologi Pembelajaran Bertahap (Duolingo Style)", h1_style))
    story.append(Paragraph(
        "DuoBasindo mengeliminasi kelemahan aplikasi isyarat lain yang langsung menguji pengguna di depan kamera. "
        "Pembelajaran dibagi menjadi dua tahap pedagogis yang terstruktur:",
        body_style
    ))
    story.append(Paragraph("• <b>Tahap A (Materi Pengenalan Isyarat Baru):</b> Pengguna diperkenalkan pada 2-3 isyarat baru. Setiap slide menampilkan nama isyarat, kategori tangan (1 atau 2 tangan), visualisasi posisi jari, dan tips kontak fisik. <i>Tidak ada batas waktu, tidak ada pengurangan nyawa, dan tanpa tekanan.</i>", bullet_style))
    story.append(Paragraph("• <b>Tahap B (Latihan Terbimbing / Guided Practice):</b> Pengguna mengerjakan kuis adaptif (pilihan ganda, tebak gerakan, dan tebak huruf). Sekitar 30% pertanyaan diambil dari materi sebelumnya (<i>spaced repetition</i>).", bullet_style))
    story.append(Paragraph("• <b>Sistem Pengulangan Soal Salah (Queue Algorithm):</b> Jika pengguna salah menjawab, nyawa berkurang 1 dan soal tersebut <b>otomatis dimasukkan kembali ke antrean paling belakang</b>. Pengguna wajib menyelesaikan semua soal dengan benar sebelum stage dinyatakan lulus.", bullet_style))
    story.append(Spacer(1, 10))

    # ==================== 5. LOGIKA ALGORITMA SISTEM (NON-AI) ====================
    story.append(Paragraph("5. Arsitektur Teknis & Logika Algoritma (100% Standard Library)", h1_style))
    story.append(Paragraph(
        "Sesuai batasan mata kuliah Pemrograman Dasar, DuoBasindo tidak menggunakan library black-box AI (Computer Vision / Machine Learning), melainkan berfokus pada inovasi algoritma murni buatan mahasiswa:",
        body_style
    ))
    story.append(Paragraph("1. <b>Rule-Based Gesture Pattern Matching:</b> Pemain merekonstruksi konfigurasi sendi tangan (ekstensi tiap jari, orientasi telapak, titik kontak) yang kemudian divalidasi menggunakan percabangan kondisional if-elif-else bersarang dan pencocokan atribut kamus.", bullet_style))
    story.append(Paragraph("2. <b>Algoritma Antrean Adaptif (Queue FIFO):</b> Soal yang salah dijawab otomatis di-requeue ke indeks antrean paling belakang (session_questions.append(current_q)), menjamin penguasaan materi 100% sebelum kelulusan stage.", bullet_style))
    story.append(Paragraph("3. <b>Fingerspelling Sequencer:</b> Penguraian kata dan nama sendiri menjadi deretan karakter string individual yang dievaluasi berurutan dengan penanganan event keyboard.", bullet_style))
    story.append(Paragraph("4. <b>Persistensi Data JSON Permanen:</b> Penyimpanan profil pemain, streak harian, inventory toko, dan leaderboard secara aman menggunakan serialisasi json.dump() dan json.load().", bullet_style))

    story.append(PageBreak())

    # ==================== 6. FITUR GAMIFIKASI & SHOP ====================
    story.append(Paragraph("6. Ekosistem Gamifikasi Lengkap", h1_style))
    story.append(Paragraph(
        "Untuk menjaga motivasi dan konsistensi belajar, DuoBasindo dilengkapi fitur gamifikasi menyeluruh:",
        body_style
    ))

    gami_data = [
        [Paragraph("Fitur", table_header), Paragraph("Mekanisme Kerja", table_header), Paragraph("Manfaat Edukatif", table_header)],
        [Paragraph("<b>Api Semangat (Streak)</b>", table_cell_bold), Paragraph("Menghitung hari belajar berturut-turut. Dilindungi item Streak Freeze jika pemain absen.", table_cell), Paragraph("Membangun kebiasaan belajar harian yang konsisten.", table_cell)],
        [Paragraph("<b>Sistem Koin & XP</b>", table_cell_bold), Paragraph("Koin dan XP diperoleh saat menyelesaikan stage dan kuis tanpa salah.", table_cell), Paragraph("Memberikan reward instan atas keberhasilan motorik.", table_cell)],
        [Paragraph("<b>Toko Power-Up</b>", table_cell_bold), Paragraph("Menjual 5 item strategis: Super Hint (bocoran skeleton), Ekstra Waktu (+15s), Double Reward (2x), Streak Freeze, dan Extra Life.", table_cell), Paragraph("Melatih pengambilan keputusan taktis pemain.", table_cell)],
        [Paragraph("<b>Flashcards Progresif</b>", table_cell_bold), Paragraph("Kartu isyarat hanya terbuka setelah stage dipelajari. Mode Abjad A-Z & Kosakata Tematik.", table_cell), Paragraph("Mendukung pembelajaran mandiri berulang.", table_cell)],
        [Paragraph("<b>Leaderboard Dinamis</b>", table_cell_bold), Paragraph("Papan peringkat kompetitif berbasis akumulasi XP bersaing dengan siswa lain.", table_cell), Paragraph("Memicu daya saing positif antar pembelajar.", table_cell)],
        [Paragraph("<b>10 Pencapaian</b>", table_cell_bold), Paragraph("Lencana kelulusan (First Sign, Murid Teladan, Tanpa Salah, Master Level 1, Grand Master, dll.) berhadiah koin.", table_cell), Paragraph("Apresiasi terhadap pencapaian milestone jangka panjang.", table_cell)],
        [Paragraph("<b>Sertifikat Digital</b>", table_cell_bold), Paragraph("Sertifikat kelulusan akbar otomatis terbit saat menuntaskan Stage 10.10 lengkap dengan stempel resmi.", table_cell), Paragraph("Bukti portofolio kelulusan pembelajaran bahasa isyarat.", table_cell)]
    ]
    t_gami = Table(gami_data, colWidths=[110, 240, 137])
    t_gami.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_gami)
    story.append(Spacer(1, 10))

    # ==================== 7. PANDUAN 10 SLIDE PRESENTASI ====================
    story.append(Paragraph("7. Panduan Struktur 10 Slide Presentasi UAS DASPRO", h1_style))
    story.append(Paragraph(
        "Panduan slide presentasi siap pakai yang dirancang sesuai alur tanya-jawab dosen penguji:",
        body_style
    ))

    slide_data = [
        [Paragraph("No", table_header), Paragraph("Judul Slide", table_header), Paragraph("Poin Utama yang Disampaikan", table_header), Paragraph("Visual yang Ditampilkan", table_header)],
        [Paragraph("1", table_cell_bold), Paragraph("Cover & Identitas", table_cell), Paragraph("Judul DuoBasindo, Nama Kelompok, NIM, dan Mata Kuliah DASPRO.", table_cell), Paragraph("Logo DuoBasindo, Dark Theme UI", table_cell)],
        [Paragraph("2", table_cell_bold), Paragraph("Latar Belakang", table_cell), Paragraph("Kesenjangan komunikasi kawan Tuli dan kelemahan buku statis.", table_cell), Paragraph("Foto perbandingan buku vs kamera interaktif", table_cell)],
        [Paragraph("3", table_cell_bold), Paragraph("Implementasi DASPRO", table_cell), Paragraph("Tabel integrasi 12 konsep materi dasar ke dalam kode Python.", table_cell), Paragraph("Diagram pemetaan materi silabus ke modul", table_cell)],
        [Paragraph("4", table_cell_bold), Paragraph("10 Level Kurikulum", table_cell), Paragraph("Struktur 10 level x 10 stage (100 stage) dari abjad ke dialog.", table_cell), Paragraph("Diagram roadmap kurikulum progresif", table_cell)],
        [Paragraph("5", table_cell_bold), Paragraph("Alur Belajar Duolingo", table_cell), Paragraph("Tahap A (Materi) & Tahap B (Kuis) + antrean ulang_soal_salah.", table_cell), Paragraph("Screenshot layar materi & latihan terbimbing", table_cell)],
        [Paragraph("6", table_cell_bold), Paragraph("Virtual Hand Simulator", table_cell), Paragraph("Rekonstruksi konfigurasi jari (ekstensi, kepal, kontak) via Tkinter Canvas.", table_cell), Paragraph("Screenshot antarmuka simulator konfigurasi tangan", table_cell)],
        [Paragraph("7", table_cell_bold), Paragraph("Logika Pattern Matching", table_cell), Paragraph("Algoritma pencocokan pola berbasis aturan if-elif-else bersarang & kamus.", table_cell), Paragraph("Diagram alur percabangan pencocokan gestur", table_cell)],
        [Paragraph("8", table_cell_bold), Paragraph("Fitur Gamifikasi", table_cell), Paragraph("Streak harian, Toko Power-Up, Flashcards, dan Leaderboard.", table_cell), Paragraph("Screenshot Toko Power-Up & Flashcards", table_cell)],
        [Paragraph("9", table_cell_bold), Paragraph("Live Demonstration", table_cell), Paragraph("Demo langsung: Materi Level 1 &rarr; Kuis &rarr; Fingerspelling eja nama.", table_cell), Paragraph("Tampilan aplikasi interaktif berjalan langsung", table_cell)],
        [Paragraph("10", table_cell_bold), Paragraph("Kesimpulan & Q&A", table_cell), Paragraph("100% Standard Library Python, ringan, portabel, sesi tanya-jawab dosen.", table_cell), Paragraph("Sertifikat kelulusan digital & ucapan terima kasih", table_cell)]
    ]
    t_slide = Table(slide_data, colWidths=[24, 100, 220, 143])
    t_slide.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_slide)

    story.append(PageBreak())

    # ==================== 8. KUNCI JAWABAN TANYA JAWAB DOSEN ====================
    story.append(Paragraph("8. Kunci Jawaban Antisipasi Pertanyaan Dosen Penguji (Q&A Defense)", h1_style))
    story.append(Paragraph(
        "Kunci jawaban terperinci yang berfokus pada pemahaman fundamental logika pemrograman Python murni:",
        body_style
    ))

    qa_list = [
        ("Q1: Bagaimana cara aplikasi menyimpan progres pengguna secara permanen?",
         "A1: Menggunakan konsep File I/O dan serialisasi JSON. Progres pengguna disimpan di duo_user.json. Saat aplikasi dijalankan, method load_user() membaca berkas dengan json.load(). Ketika pengguna menyelesaikan level atau berbelanja di toko, method save_user() memanggil json.dump() untuk menyimpan data ke disk secara persisten."),
        ("Q2: Bagaimana logika pengulangan soal salah (ulang_soal_salah) diimplementasikan?",
         "A2: Menerapkan struktur data antrean (Queue) berbasis List. Saat jawaban pengguna salah, soal tersebut di-append kembali ke akhir antrean (session_questions.append(current_q)) dan nyawa dikurangi 1. Dengan demikian, panjang antrean bertambah dan soal yang salah wajib dijawab benar sebelum sesi berakhir."),
        ("Q3: Mengapa kurikulum disimpan dalam bentuk Nested Dictionary?",
         "A3: Dictionary menyediakan kompleksitas waktu pencarian O(1) berdasarkan key. Mengingat aplikasi memiliki 100 stage dan 26 huruf dengan banyak atribut (deskripsi, tips, target, XP), Nested Dictionary memungkinkan akses data langsung seperti ALL_LETTERS['B']['tips'] tanpa perlu melakukan perulangan pencarian berulang kali."),
        ("Q4: Di mana letak penerapan Object-Oriented Programming (OOP)?",
         "A4: Sistem menerapkan modularitas OOP dengan memisahkan 2 Class utama: DuoDataManager (mengenkapsulasi data pengguna, streak, toko, inventori, dan file I/O) dan DuoBisindoApp (mengenkapsulasi antarmuka visual Tkinter, logika kuis, dan event loop)."),
        ("Q5: Mengapa tidak menggunakan Machine Learning / Computer Vision?",
         "A5: Karena mata kuliah ini adalah Pemrograman Dasar (DASPRO) yang berfokus pada penguasaan fundamental logika pemrograman murni (Struktur Data, Percabangan, Perulangan, Antrean, File I/O, dan OOP dasar). Menggunakan library AI seperti MediaPipe/Scikit-Learn justru menjadi black-box yang menutupi logika kode mahasiswa. Dengan Rule-Based Pattern Matching dan Virtual Hand Simulator, seluruh logika evaluasi 100% dikerjakan oleh mahasiswa sendiri!"),
        ("Q6: Apakah aplikasi ini membutuhkan koneksi internet atau library eksternal?",
         "A6: Tidak, aplikasi ini 100% murni menggunakan Standard Library Python bawaan (Tkinter, JSON, random, datetime, winsound). Dapat dijalankan secara offline di komputer mana pun tanpa perlu pip install paket luar.")
    ]

    for q, a in qa_list:
        qa_card = [
            [Paragraph(f"<b>{q}</b>", table_cell_bold)],
            [Paragraph(a, table_cell)]
        ]
        t_qa = Table(qa_card, colWidths=[487])
        t_qa.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F1F5F9")),
            ('BACKGROUND', (0,1), (-1,1), colors.HexColor("#FFFFFF")),
            ('BOX', (0,0), (-1,-1), 0.75, colors.HexColor("#CBD5E1")),
            ('LINEBELOW', (0,0), (-1,0), 0.5, colors.HexColor("#CBD5E1")),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 7),
            ('RIGHTPADDING', (0,0), (-1,-1), 7),
        ]))
        story.append(t_qa)
        story.append(Spacer(1, 6))

    # ==================== BUILD DOCUMENT ====================
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"[OK] Berhasil menghasilkan file PDF: {filename}")

if __name__ == '__main__':
    target_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Proposal_DuoBasindo_UAS_DASPRO.pdf'))
    build_pdf(target_path)
