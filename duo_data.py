"""
=============================================================================
  DUOBISINDO - Data Manager & Master Curriculum Engine (10 Levels x 10 Stages)
  Mengatur User Profile, 10 Level Kurikulum, 100 Stage, Vocabulary, Soal AI
=============================================================================
"""

import os
import json
import datetime
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
VIDEOS_DIR = os.path.join(BASE_DIR, 'assets', 'videos')
os.makedirs(DATA_DIR, exist_ok=True)


def get_video_path(key):
    """Mengembalikan path file animasi video (.gif) untuk huruf atau kosakata bila tersedia."""
    if not key:
        return None
    p = os.path.join(VIDEOS_DIR, f"{key}.gif")
    return p if os.path.exists(p) else None

USER_FILE = os.path.join(DATA_DIR, 'duo_user.json')
LEADERBOARD_FILE = os.path.join(DATA_DIR, 'duo_leaderboard.json')
LOCAL_USERS_FILE = os.path.join(DATA_DIR, 'duo_local_users.json')

# 1. DATABASE 26 HURUF ABJAD BISINDO (A - Z)
ALL_LETTERS = {
    'A': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf A',
        'desc': 'Kedua ujung jari telunjuk bertemu di atas membentuk atap segitiga /\\.',
        'tips': 'Sentuhkan ujung jari telunjuk tangan kiri dan kanan di depan dada membentuk segitiga.'
    },
    'B': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf B',
        'desc': 'Dua jari telunjuk melengkung membentuk 2 lengkungan huruf B.',
        'tips': 'Telunjuk tangan kanan melengkung menempel di telunjuk kiri.'
    },
    'C': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf C',
        'desc': '1 tangan terbuka melengkung membentuk huruf C.',
        'tips': 'Buka telapak tangan ke samping dan lengkungkan menyerupai huruf C.'
    },
    'D': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf D',
        'desc': 'Telunjuk kiri lurus ke atas, telunjuk kanan melengkung menempel.',
        'tips': 'Telunjuk kiri vertikal, telunjuk kanan melengkung membentuk perut huruf D.'
    },
    'E': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf E',
        'desc': '1 tangan mengepal, 4 ujung jari ditekuk ke dalam menyentuh ibu jari.',
        'tips': 'Tekuk keempat jari ke dalam telapak hingga menyentuh ibu jari.'
    },
    'F': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf F',
        'desc': 'Dua jari telunjuk saling menyilang mendatar rapat.',
        'tips': 'Posisikan telunjuk kedua tangan mendatar horizontal saling bersentuhan.'
    },
    'G': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf G',
        'desc': 'Kedua tangan mengepal berdampingan mendatar.',
        'tips': 'Kepalkan kedua tangan dan sejajarkan berdampingan mendatar di depan dada.'
    },
    'H': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf H',
        'desc': 'Telunjuk kiri tegak, telunjuk kanan melintang mendatar di atasnya.',
        'tips': 'Telunjuk kiri tegak vertikal, lalu letakkan telunjuk kanan horizontal di atasnya.'
    },
    'I': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf I',
        'desc': '1 tangan jari kelingking tegak lurus ke atas.',
        'tips': 'Kepalkan tangan lalu tegakkan hanya jari kelingking lurus ke atas.'
    },
    'J': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf J',
        'desc': '1 tangan kelingking meliuk di udara membentuk huruf J.',
        'tips': 'Tegakkan kelingking lalu gerakkan meliuk membentuk kait huruf J.'
    },
    'K': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf K',
        'desc': 'Telunjuk kiri tegak, telunjuk & jempol kanan membentuk V menempel.',
        'tips': 'Telunjuk kiri vertikal, jari telunjuk dan jempol kanan membentuk cabang huruf K.'
    },
    'L': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf L',
        'desc': '1 tangan jempol & telunjuk membentuk sudut 90 derajat siku-siku.',
        'tips': 'Buka ibu jari dan jari telunjuk hingga membentuk sudut siku-siku huruf L.'
    },
    'M': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf M',
        'desc': 'Telapak kiri terbuka mendatar, 3 jari kanan ditaruh di atasnya.',
        'tips': 'Buka telapak kiri menghadap atas, tempelkan 3 jari tangan kanan di atasnya.'
    },
    'N': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf N',
        'desc': 'Telapak kiri terbuka mendatar, 2 jari kanan ditaruh di atasnya.',
        'tips': 'Buka telapak kiri, tempelkan 2 jari tangan kanan (telunjuk & tengah) di atasnya.'
    },
    'O': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf O',
        'desc': '1 tangan membentuk lingkaran penuh huruf O.',
        'tips': 'Temukan ujung semua jari dengan ibu jari membentuk lingkaran bulat huruf O.'
    },
    'P': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf P',
        'desc': 'Telunjuk kiri tegak, jari kanan membentuk lingkaran di pucuk atas.',
        'tips': 'Telunjuk kiri tegak lurus, tangan kanan membuat bulatan melingkari ujung telunjuk kiri.'
    },
    'Q': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf Q',
        'desc': 'Tangan kiri membentuk lingkaran, telunjuk kanan mengarah ke bawah.',
        'tips': 'Tangan kiri membuat lingkaran O, telunjuk kanan menempel di bawah lingkaran.'
    },
    'R': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf R',
        'desc': '1 tangan telunjuk dan jari tengah saling menyilang rapat.',
        'tips': 'Tegakkan jari telunjuk dan jari tengah lalu silangkan keduanya rapat.'
    },
    'S': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf S',
        'desc': 'Kedua jari kelingking saling mengait / bertemu di depan dada.',
        'tips': 'Kepalkan kedua tangan, lalu tautkan kedua jari kelingking di depan dada.'
    },
    'T': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf T',
        'desc': 'Telunjuk kiri tegak, telunjuk kanan melintang di tengahnya.',
        'tips': 'Telunjuk kiri tegak vertikal, telunjuk kanan melintang tegak lurus di bagian tengah.'
    },
    'U': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf U',
        'desc': '1 tangan telunjuk dan jari tengah tegak rapat ke atas.',
        'tips': 'Rapatkan jari telunjuk dan jari tengah lalu tegakkan lurus ke atas.'
    },
    'V': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf V',
        'desc': '1 tangan telunjuk dan jari tengah membentuk huruf V (peace).',
        'tips': 'Buka jari telunjuk dan tengah membentuk huruf V dengan sudut terbuka.'
    },
    'W': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf W',
        'desc': 'Tiga jari kedua tangan saling silang mengait.',
        'tips': 'Buka 3 jari kedua tangan dan silangkan jari-jarinya menyerupai bentuk W.'
    },
    'X': {
        'hands': 2,
        'category': '2 Tangan',
        'title': 'Huruf X',
        'desc': 'Kedua jari telunjuk saling bersilang membentuk huruf X.',
        'tips': 'Silangkan jari telunjuk tangan kanan dan telunjuk tangan kiri di depan dada.'
    },
    'Y': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf Y',
        'desc': '1 tangan jempol dan kelingking terbuka (tanda shaka).',
        'tips': 'Buka lebar ibu jari dan kelingking, tekuk ketiga jari lainnya ke dalam telapak.'
    },
    'Z': {
        'hands': 1,
        'category': '1 Tangan',
        'title': 'Huruf Z',
        'desc': '1 tangan telunjuk meliuk di udara membentuk huruf Z.',
        'tips': 'Gunakan jari telunjuk untuk menggambar pola zig-zag huruf Z di udara.'
    }
}

# 2. ATURAN REKONSTRUKSI ISYARAT (RULE-BASED PATTERN MATCHING)
POSE_RULES = {
    'A': {'hands': 2, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'ujung_bertemu'},
    'B': {'hands': 2, 'index': 'melengkung', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menempel'},
    'C': {'hands': 1, 'index': 'melengkung', 'thumb': 'terbuka', 'others': 'melengkung', 'contact': 'tidak_ada'},
    'D': {'hands': 2, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menempel'},
    'E': {'hands': 1, 'index': 'tekuk', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'tidak_ada'},
    'F': {'hands': 2, 'index': 'mendatar', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menyilang'},
    'G': {'hands': 2, 'index': 'tekuk', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menempel'},
    'H': {'hands': 2, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menyilang'},
    'I': {'hands': 1, 'index': 'tekuk', 'thumb': 'tekuk', 'others': 'lurus', 'contact': 'tidak_ada'},
    'J': {'hands': 1, 'index': 'tekuk', 'thumb': 'tekuk', 'others': 'melengkung', 'contact': 'tidak_ada'},
    'K': {'hands': 2, 'index': 'lurus', 'thumb': 'terbuka', 'others': 'tekuk', 'contact': 'menempel'},
    'L': {'hands': 1, 'index': 'lurus', 'thumb': 'terbuka', 'others': 'tekuk', 'contact': 'tidak_ada'},
    'M': {'hands': 2, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'lurus', 'contact': 'menempel'},
    'N': {'hands': 2, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menempel'},
    'O': {'hands': 1, 'index': 'melengkung', 'thumb': 'melengkung', 'others': 'melengkung', 'contact': 'tidak_ada'},
    'P': {'hands': 2, 'index': 'melengkung', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menempel'},
    'Q': {'hands': 2, 'index': 'melengkung', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menempel'},
    'R': {'hands': 1, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'lurus', 'contact': 'tidak_ada'},
    'S': {'hands': 2, 'index': 'tekuk', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menempel'},
    'T': {'hands': 2, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menempel'},
    'U': {'hands': 1, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'lurus', 'contact': 'tidak_ada'},
    'V': {'hands': 1, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'tidak_ada'},
    'W': {'hands': 2, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'lurus', 'contact': 'menempel'},
    'X': {'hands': 2, 'index': 'mendatar', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'menyilang'},
    'Y': {'hands': 1, 'index': 'tekuk', 'thumb': 'terbuka', 'others': 'lurus', 'contact': 'tidak_ada'},
    'Z': {'hands': 1, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'tidak_ada'}
}

# 3. DATABASE KOSAKATA & ISYARAT TEMATIK (Level 2 - 10)
VOCAB_DATA = {
    # Angka & Bilangan (Level 2)
    'ANGKA_1': {'title': 'Angka 1', 'desc': 'Jari telunjuk tegak ke atas, empat jari lainnya mengepal.', 'tips': 'Arahkan telunjuk tegak ke atas dengan mantap.', 'cat': 'Angka'},
    'ANGKA_2': {'title': 'Angka 2', 'desc': 'Jari telunjuk dan tengah tegak ke atas membentuk huruf V.', 'tips': 'Tegakkan telunjuk dan tengah seperti simbol peace.', 'cat': 'Angka'},
    'ANGKA_3': {'title': 'Angka 3', 'desc': 'Jari telunjuk, tengah, dan manis tegak lurus ke atas.', 'tips': 'Tiga jari tegak, jempol menahan kelingking.', 'cat': 'Angka'},
    'ANGKA_4': {'title': 'Angka 4', 'desc': 'Empat jari tegak ke atas, ibu jari ditekuk ke dalam telapak.', 'tips': 'Buka 4 jari lurus, tekuk ibu jari ke dalam.', 'cat': 'Angka'},
    'ANGKA_5': {'title': 'Angka 5', 'desc': 'Kelima jari tangan terbuka lebar menghadap ke depan.', 'tips': 'Buka seluruh telapak tangan menghadap kamera.', 'cat': 'Angka'},
    'ANGKA_10': {'title': 'Angka 10', 'desc': 'Ibu jari mengacung (jempol) lalu digoyangkan ke samping.', 'tips': 'Acungkan jempol lalu gerakkan ke samping satu kali.', 'cat': 'Angka'},
    'PULUHAN': {'title': 'Puluhan (20)', 'desc': 'Menunjukkan angka dua diikuti gerakan angka puluhan.', 'tips': 'Perhatikan gerakan tangan pada video peragaan angka 20.', 'cat': 'Angka'},
    'ANGKA_30': {'title': 'Angka 30', 'desc': 'Isyarat angka tiga diikuti pola puluhan.', 'tips': 'Perhatikan transisi jari tiga ke puluhan.', 'cat': 'Angka'},
    'ANGKA_40': {'title': 'Angka 40', 'desc': 'Isyarat angka empat diikuti pola puluhan.', 'tips': 'Tegakkan empat jari lalu lanjutkan pola puluhan.', 'cat': 'Angka'},
    'ANGKA_50': {'title': 'Angka 50', 'desc': 'Isyarat angka lima diikuti pola puluhan.', 'tips': 'Buka lima jari lalu lanjutkan pola puluhan.', 'cat': 'Angka'},
    'RATUSAN': {'title': 'Ratusan (100)', 'desc': 'Menunjukkan angka satu diikuti gerakan ratusan.', 'tips': 'Perhatikan gerakan jari pada video peragaan angka 100.', 'cat': 'Angka'},
    'ANGKA_200': {'title': 'Angka 200', 'desc': 'Menunjukkan angka dua diikuti gerakan ratusan.', 'tips': 'Angka 2 lalu geser gerakan ratusan.', 'cat': 'Angka'},
    'ANGKA_300': {'title': 'Angka 300', 'desc': 'Menunjukkan angka tiga diikuti gerakan ratusan.', 'tips': 'Angka 3 lalu geser gerakan ratusan.', 'cat': 'Angka'},
    'ANGKA_400': {'title': 'Angka 400', 'desc': 'Menunjukkan angka empat diikuti gerakan ratusan.', 'tips': 'Angka 4 lalu geser gerakan ratusan.', 'cat': 'Angka'},
    'ANGKA_500': {'title': 'Angka 500', 'desc': 'Menunjukkan angka lima diikuti gerakan ratusan.', 'tips': 'Angka 5 lalu geser gerakan ratusan.', 'cat': 'Angka'},

    # Salam & Perkenalan (Level 3)
    'HALO': {'title': 'Halo / Hai', 'desc': 'Telapak tangan terbuka di samping pelipis melambai ramah ke depan.', 'tips': 'Lambaikan tangan dari samping dahi ke arah depan.', 'cat': 'Salam'},
    'SELAMAT_PAGI': {'title': 'Selamat Pagi', 'desc': 'Isyarat selamat (tangan ke dada) lalu matahari naik dari bawah ke atas.', 'tips': 'Tangan mendatar bergerak naik melambangkan fajar terbit.', 'cat': 'Salam'},
    'SELAMAT_SIANG': {'title': 'Selamat Siang', 'desc': 'Isyarat selamat diikuti tangan tegak lurus ke atas.', 'tips': 'Tangan menunjuk lurus ke atas melambangkan matahari di puncak.', 'cat': 'Salam'},
    'SELAMAT_MALAM': {'title': 'Selamat Malam', 'desc': 'Isyarat selamat lalu tangan melengkung turun ke bawah.', 'tips': 'Tangan bergerak turun melambangkan matahari terbenam.', 'cat': 'Salam'},
    'TERIMA_KASIH': {'title': 'Terima Kasih', 'desc': 'Ujung jari menyentuh dagu lalu bergerak maju terbuka ke lawan bicara.', 'tips': 'Sentuh dagu/bibir lalu buka telapak tangan ke depan.', 'cat': 'Salam'},
    'MAAF': {'title': 'Maaf', 'desc': 'Tangan mengepal mengusap melingkar di atas dada/hati.', 'tips': 'Putar kepalan tangan di dada kiri dengan wajah tulus.', 'cat': 'Salam'},
    'NAMA_SAYA': {'title': 'Nama Saya', 'desc': 'Menyentuh dada lalu menunjukkan isyarat nama (jari N disilangkan).', 'tips': 'Sentuh dada sendiri lalu ketukkan dua jari nama.', 'cat': 'Salam'},
    'ASAL_DAERAH': {'title': 'Asal / Dari Mana', 'desc': 'Kedua jari telunjuk saling menarik mundur ke arah tubuh.', 'tips': 'Tarik telunjuk ke arah badan dengan alis terangkat bertanya.', 'cat': 'Salam'},

    # Keluarga & Orang Terdekat (Level 4)
    'AYAH': {'title': 'Ayah / Bapak', 'desc': 'Ibu jari menempel di pelipis atau dahi (zona atas wajah).', 'tips': 'Ibu jari menyentuh dahi atau samping kepala (zona pria).', 'cat': 'Keluarga'},
    'IBU': {'title': 'Ibu / Mama', 'desc': 'Ibu jari menyentuh dagu atau pipi bawah (zona bawah wajah).', 'tips': 'Sentuhkan ibu jari ke dagu atau rahang bawah (zona wanita).', 'cat': 'Keluarga'},
    'KAKAK': {'title': 'Kakak', 'desc': 'Isyarat saudara diikuti tangan diangkat naik (lebih tua).', 'tips': 'Tunjukkan isyarat saudara lalu naikkan tangan ke atas.', 'cat': 'Keluarga'},
    'ADIK': {'title': 'Adik', 'desc': 'Isyarat saudara diikuti tangan diturunkan (lebih muda).', 'tips': 'Tunjukkan isyarat saudara lalu turunkan tangan ke bawah.', 'cat': 'Keluarga'},
    'KAKEK': {'title': 'Kakek', 'desc': 'Isyarat laki-laki diikuti gerakan garis usia sepuh.', 'tips': 'Perhatikan gerakan tangan di area wajah dan depan dada pada video.', 'cat': 'Keluarga'},
    'NENEK': {'title': 'Nenek', 'desc': 'Isyarat perempuan diikuti gerakan garis usia sepuh.', 'tips': 'Perhatikan gerakan tangan di area dagu dan depan dada pada video.', 'cat': 'Keluarga'},
    'TEMAN': {'title': 'Teman', 'desc': 'Kedua jari telunjuk saling mengait erat satu sama lain.', 'tips': 'Tautkan kedua telunjuk bergantian melambangkan persahabatan.', 'cat': 'Keluarga'},
    'SAHABAT': {'title': 'Sahabat', 'desc': 'Gerakan isyarat kedekatan erat untuk sahabat dekat.', 'tips': 'Ikuti gerakan kedua tangan pada video peragaan sahabat.', 'cat': 'Keluarga'},
    'GURU': {'title': 'Guru / Pengajar', 'desc': 'Kedua tangan di samping pelipis bergerak maju membagikan ilmu.', 'tips': 'Ujung jari menguncup di samping dahi lalu membuka ke depan.', 'cat': 'Keluarga'},

    # Aktivitas Sehari-hari (Level 5)
    'MAKAN': {'title': 'Makan', 'desc': 'Ujung jari menguncup digerakkan berulang menuju mulut.', 'tips': 'Kuncupkan jari seperti memegang makanan lalu arahkan ke bibir.', 'cat': 'Aktivitas'},
    'MINUM': {'title': 'Minum', 'desc': 'Tangan memegang cangkir imajiner lalu dimiringkan ke mulut.', 'tips': 'Bentuk cangkir dengan tangan lalu miringkan ke arah mulut.', 'cat': 'Aktivitas'},
    'TIDUR': {'title': 'Tidur', 'desc': 'Kedua telapak rapat di samping pipi sambil memiringkan kepala.', 'tips': 'Rapatkan tangan di pipi seperti bantal tidur.', 'cat': 'Aktivitas'},
    'BANGUN': {'title': 'Bangun Tidur', 'desc': 'Gerakan membuka mata/badan tegak menandakan bangun dari tidur.', 'tips': 'Perhatikan ekspresi dan gerakan tangan saat bangun pada video.', 'cat': 'Aktivitas'},
    'BELAJAR': {'title': 'Belajar', 'desc': 'Tangan kiri membuka buku, tangan kanan memindahkan ilmu ke dahi.', 'tips': 'Sentuh telapak kiri mendatar lalu sentuhkan ke dahi berkali-kali.', 'cat': 'Aktivitas'},
    'BEKERJA': {'title': 'Bekerja', 'desc': 'Kedua pergelangan tangan saling mengetuk berulang.', 'tips': 'Ketukkan kepalan tangan kanan ke pergelangan tangan kiri.', 'cat': 'Aktivitas'},
    'OLAHRAGA': {'title': 'Olahraga / Bermain', 'desc': 'Kedua tangan mengepal mengayun riang seperti berlari.', 'tips': 'Kepalkan tangan dan ayunkan mantap di samping badan.', 'cat': 'Aktivitas'},

    # Makanan & Minuman (Level 6)
    'NASI': {'title': 'Nasi', 'desc': 'Tangan kiri menadah mangkuk, tangan kanan menyuap dengan sendok.', 'tips': 'Gerakan menyuap nasi dari telapak kiri ke mulut.', 'cat': 'Kuliner'},
    'AIR': {'title': 'Air Mineral', 'desc': 'Jari telunjuk menyentuh dagu bawah bibir satu kali.', 'tips': 'Ketukkan telunjuk tegak ke dagu depan.', 'cat': 'Kuliner'},
    'KOPI': {'title': 'Kopi', 'desc': 'Tangan kanan mengepal memutar di atas tangan kiri menggiling kopi.', 'tips': 'Putar tangan kanan di atas kepalan kiri melingkar.', 'cat': 'Kuliner'},
    'MANIS': {'title': 'Manis', 'desc': 'Ujung jari mengusap bibir bawah sambil tersenyum manis.', 'tips': 'Usapkan ujung jari di bibir bawah ke samping.', 'cat': 'Kuliner'},
    'PEDAS': {'title': 'Pedas', 'desc': 'Tangan mengipas di depan mulut terbuka menunjukkan rasa panas.', 'tips': 'Kipas tangan di depan bibir yang terbuka lebar.', 'cat': 'Kuliner'},
    'PESAN_MAKAN': {'title': 'Pesan Makanan', 'desc': 'Menunjuk buku menu lalu menunjuk ke arah pelayan ramah.', 'tips': 'Buka telapak menu lalu arahkan jari ke depan.', 'cat': 'Kuliner'},

    # Waktu, Hari, Cuaca (Level 7)
    'SENIN': {'title': 'Hari Senin', 'desc': 'Isyarat hari pertama dalam pekan (Senin).', 'tips': 'Ikuti gerakan tangan pada video peragaan Hari Senin.', 'cat': 'Waktu'},
    'SELASA': {'title': 'Hari Selasa', 'desc': 'Isyarat hari kedua dalam pekan (Selasa).', 'tips': 'Ikuti gerakan tangan pada video peragaan Hari Selasa.', 'cat': 'Waktu'},
    'RABU': {'title': 'Hari Rabu', 'desc': 'Isyarat hari ketiga dalam pekan (Rabu).', 'tips': 'Ikuti gerakan tangan pada video peragaan Hari Rabu.', 'cat': 'Waktu'},
    'KAMIS': {'title': 'Hari Kamis', 'desc': 'Isyarat hari keempat dalam pekan (Kamis).', 'tips': 'Ikuti gerakan tangan pada video peragaan Hari Kamis.', 'cat': 'Waktu'},
    'JUMAT': {'title': 'Hari Jumat', 'desc': 'Isyarat hari kelima dalam pekan (Jumat).', 'tips': 'Ikuti gerakan tangan pada video peragaan Hari Jumat.', 'cat': 'Waktu'},
    'SABTU': {'title': 'Hari Sabtu', 'desc': 'Isyarat hari keenam dalam pekan (Sabtu).', 'tips': 'Ikuti gerakan tangan pada video peragaan Hari Sabtu.', 'cat': 'Waktu'},
    'MINGGU': {'title': 'Hari Minggu', 'desc': 'Isyarat hari ketujuh dalam pekan (Minggu).', 'tips': 'Ikuti gerakan tangan pada video peragaan Hari Minggu.', 'cat': 'Waktu'},
    'HARI_INI': {'title': 'Hari Ini', 'desc': 'Kedua tangan terbuka telapak menghadap atas dihentakkan turun.', 'tips': 'Hentakkan kedua tangan ke bawah dengan tegas di depan tubuh.', 'cat': 'Waktu'},
    'BESOK': {'title': 'Besok', 'desc': 'Ibu jari di pipi bergerak melompat maju ke depan.', 'tips': 'Gerakkan jempol dari pipi melompat ke depan menandakan esok hari.', 'cat': 'Waktu'},
    'KEMARIN': {'title': 'Kemarin', 'desc': 'Ibu jari mengarah ke belakang bahu melewati pundak.', 'tips': 'Arahkan jempol ke belakang pundak menandakan waktu yang lalu.', 'cat': 'Waktu'},
    'HUJAN': {'title': 'Hujan', 'desc': 'Kedua tangan bergerak turun dari atas ke bawah sambil jari bergetar.', 'tips': 'Gerakkan jari-jari turun melambangkan rintik air hujan lebat.', 'cat': 'Waktu'},
    'PANAS': {'title': 'Cuaca Panas', 'desc': 'Gerakan tangan menggambarkan hawa panas/terik.', 'tips': 'Ikuti gerakan tangan dan ekspresi wajah pada video Panas.', 'cat': 'Waktu'},
    'JANJI_TEMU': {'title': 'Janji Bertemu', 'desc': 'Kedua jari telunjuk bertemu tegak saling mengait di depan dada.', 'tips': 'Pertemukan kedua telunjuk di tengah tanda sepakat bertemu.', 'cat': 'Waktu'},

    # Tempat & Transportasi (Level 8)
    'RUMAH': {'title': 'Rumah', 'desc': 'Kedua telapak tangan bertemu membentuk atap segitiga di depan dada.', 'tips': 'Rapatkan ujung-ujung jari kedua tangan membentuk atap rumah.', 'cat': 'Tempat'},
    'SEKOLAH': {'title': 'Sekolah', 'desc': 'Isyarat rumah diikuti gerakan isyarat belajar (buku & dahi).', 'tips': 'Bentuk atap rumah lalu lakukan isyarat belajar.', 'cat': 'Tempat'},
    'BUS': {'title': 'Bus', 'desc': 'Isyarat kendaraan umum bus dengan gerakan kemudi besar.', 'tips': 'Ikuti gerakan kedua tangan memegang setir bus pada video.', 'cat': 'Transportasi'},
    'MOBIL': {'title': 'Mobil', 'desc': 'Isyarat mobil dengan gerakan memegang kemudi.', 'tips': 'Ikuti gerakan mengemudi mobil pada video.', 'cat': 'Transportasi'},
    'MOTOR': {'title': 'Sepeda Motor', 'desc': 'Isyarat motor dengan gerakan memutar stang gas.', 'tips': 'Ikuti gerakan tangan memegang stang motor pada video.', 'cat': 'Transportasi'},
    'KIRI': {'title': 'Arah Kiri', 'desc': 'Jari telunjuk menunjuk tegas ke sisi kiri tubuh.', 'tips': 'Tunjuk ke sebelah kiri tubuh dengan mantap.', 'cat': 'Arah'},
    'KANAN': {'title': 'Arah Kanan', 'desc': 'Jari telunjuk menunjuk tegas ke sisi kanan tubuh.', 'tips': 'Tunjuk ke sebelah kanan tubuh dengan mantap.', 'cat': 'Arah'},
    'LURUS': {'title': 'Jalan Lurus', 'desc': 'Kedua telapak tangan tegak sejajar mendorong lurus ke depan.', 'tips': 'Dorong kedua telapak tangan maju ke depan secara lurus.', 'cat': 'Arah'},
    'TOLONG': {'title': 'Tolong / Bantuan', 'desc': 'Telapak tangan kiri menopang kepalan tangan kanan mendorong ke atas.', 'tips': 'Topang kepalan tangan kanan lalu dorong ke atas tanda meminta tolong.', 'cat': 'Bantuan'},

    # Perasaan & Ekspresi (Level 9)
    'SENANG': {'title': 'Senang / Gembira', 'desc': 'Kedua tangan terbuka mengusap dada ke atas dengan senyum lebar ceria.', 'tips': 'Usapkan tangan ke atas di dada sambil tersenyum bahagia.', 'cat': 'Emosi'},
    'SEDIH': {'title': 'Sedih', 'desc': 'Ujung jari menetes turun dari bawah mata seperti air mata berduka.', 'tips': 'Teteskan jari dari bawah kelopak mata dengan ekspresi murung.', 'cat': 'Emosi'},
    'MARAH': {'title': 'Marah', 'desc': 'Jari mencakar di depan dada dengan alis bertaut tajam dan tatapan tegas.', 'tips': 'Cengkeramkan jari di depan dada dengan ekspresi geram.', 'cat': 'Emosi'},
    'TAKUT': {'title': 'Takut', 'desc': 'Kedua tangan menyilang gemetar mendekap dada dengan mata waspada.', 'tips': 'Dekapkan kedua tangan ke dada sambil membelalakkan mata.', 'cat': 'Emosi'},

    # Percakapan Utuh (Level 10)
    'APA_KABAR': {'title': 'Apa Kabar?', 'desc': 'Isyarat kabar (tangan di dada) lalu telapak membuka bertanya.', 'tips': 'Sentuh dada lalu buka telapak ke depan dengan senyum ramah.', 'cat': 'Dialog'},
    'SENANG_BERTEMU': {'title': 'Senang Bertemu Anda', 'desc': 'Isyarat senang (usap dada) diikuti isyarat bertemu (dua telunjuk bertemu).', 'tips': 'Usap dada dengan senyum lalu pertemukan kedua jari telunjuk.', 'cat': 'Dialog'},
    'SAMPAI_JUMPA': {'title': 'Sampai Jumpa Lagi', 'desc': 'Melambaikan tangan ke depan lalu membuat isyarat bertemu lagi.', 'tips': 'Lambaikan tangan ramah ke lawan bicara.', 'cat': 'Dialog'}
}

# 3. STRUKTUR 10 LEVEL KURIKULUM LENGKAP DUOBISINDO
LEVELS = [
    {
        'id': 1,
        'title': 'Level 1: Alfabet BISINDO',
        'subtitle': 'Mengenal abjad A-Z lewat isyarat 1 & 2 tangan',
        'desc': 'Pemain mengenal huruf lewat gerakan dua tangan. Stage 1 sampai 5 memperkenalkan huruf A-E, F-J, K-O, P-T, dan U-Z. Stage 6 melatih tebak huruf dari video, stage 7 mencocokkan huruf dengan isyaratnya, stage 8 melatih mengeja nama pendek, stage 9 mengulas seluruh huruf, dan stage 10 adalah ujian mengeja nama sendiri.',
        'reward_xp': 100,
        'reward_coins': 40,
        'icon': '🔤',
        'color': '#58CC02', # Duolingo Feather Green
        'stages_count': 10
    },
    {
        'id': 2,
        'title': 'Level 2: Angka dan Bilangan',
        'subtitle': 'Belajar angka 1-100, jumlah benda, usia, dan harga',
        'desc': 'Stage 1 sampai 4 mengajarkan angka 1-10, 11-20, puluhan, dan ratusan. Stage 5 dan 6 melatih menebak angka dan menyebutkan jumlah benda, stage 7 membahas usia dan nomor telepon, stage 8 membahas uang dan harga, stage 9 mengulas seluruh materi, dan stage 10 adalah ujian berhitung dengan isyarat.',
        'reward_xp': 110,
        'reward_coins': 45,
        'icon': '🔢',
        'color': '#1CB0F6', # Duolingo Sky Blue
        'stages_count': 10
    },
    {
        'id': 3,
        'title': 'Level 3: Salam dan Perkenalan',
        'subtitle': 'Sapaan halo, terima kasih, maaf, dan perkenalan diri',
        'desc': 'Stage 1 sampai 4 berisi isyarat halo, selamat pagi/siang/malam, terima kasih, dan maaf. Stage 5 dan 6 mengajarkan cara menanyakan dan menyebutkan nama serta asal. Stage 7 melatih sopan santun seperti permisi dan tolong, stage 8 melatih perkenalan diri singkat, stage 9 mengulas, dan stage 10 adalah ujian dialog perkenalan dengan karakter dalam game.',
        'reward_xp': 120,
        'reward_coins': 50,
        'icon': '🤝',
        'color': '#FF9600', # Duolingo Fire Orange
        'stages_count': 10
    },
    {
        'id': 4,
        'title': 'Level 4: Keluarga dan Orang Terdekat',
        'subtitle': 'Mengenal ayah, ibu, saudara, kakek-nenek, dan teman',
        'desc': 'Stage 1 sampai 3 mengenalkan ayah, ibu, kakak, dan adik, lalu kakek, nenek, paman, dan bibi, kemudian teman, guru, dan tetangga. Stage 4 dan 5 melatih menyebutkan anggota keluarga sendiri, stage 6 melatih menanyakan jumlah saudara, stage 7 menceritakan pekerjaan keluarga, stage 8 melatih deskripsi keluarga sederhana, stage 9 mengulas, dan stage 10 adalah ujian menceritakan silsilah keluarga.',
        'reward_xp': 130,
        'reward_coins': 55,
        'icon': '👨‍👩‍👧‍👦',
        'color': '#CE82FF', # Duolingo Royal Purple
        'stages_count': 10
    },
    {
        'id': 5,
        'title': 'Level 5: Aktivitas Sehari-hari',
        'subtitle': 'Belajar kata kerja umum dan rutinitas harian',
        'desc': 'Pemain belajar kata kerja umum. Stage 1 sampai 5 mengajarkan makan-minum, tidur-bangun, mandi-berpakaian, belajar-bekerja, dan bermain-olahraga. Stage 6 dan 7 melatih menyusun kalimat subjek dan kata kerja, stage 8 melatih menanyakan kegiatan orang lain, stage 9 mengulas, dan stage 10 adalah ujian menceritakan rutinitas harian.',
        'reward_xp': 140,
        'reward_coins': 60,
        'icon': '🏃',
        'color': '#FFC800', # Duolingo Crown Gold
        'stages_count': 10
    },
    {
        'id': 6,
        'title': 'Level 6: Makanan dan Minuman',
        'subtitle': 'Makanan pokok, lauk, buah, rasa, dan pesan makanan',
        'desc': 'Stage 1 sampai 4 mengajarkan makanan pokok, lauk, buah dan sayur, serta minuman. Stage 5 mengenalkan rasa seperti manis, asin, dan pedas, stage 6 melatih menyatakan suka atau tidak suka, stage 7 melatih memesan makanan, stage 8 melatih percakapan di warung atau restoran, stage 9 mengulas, dan stage 10 adalah ujian simulasi memesan makanan.',
        'reward_xp': 150,
        'reward_coins': 65,
        'icon': '🍲',
        'color': '#FF4B4B', # Duolingo Coral Red
        'stages_count': 10
    },
    {
        'id': 7,
        'title': 'Level 7: Waktu, Hari, dan Cuaca',
        'subtitle': 'Nama hari, jam, konsep waktu, cuaca, dan janji temu',
        'desc': 'Stage 1 sampai 3 membahas hari, bulan, dan musim, kemudian jam dan bagian hari. Stage 4 dan 5 membahas kemarin, hari ini, dan besok, lalu cuaca. Stage 6 melatih menanyakan jam, stage 7 melatih membuat janji, stage 8 melatih membicarakan rencana, stage 9 mengulas, dan stage 10 adalah ujian membuat janji bertemu dengan teman.',
        'reward_xp': 160,
        'reward_coins': 70,
        'icon': '⏰',
        'color': '#00CD9C', # Duolingo Turquoise
        'stages_count': 10
    },
    {
        'id': 8,
        'title': 'Level 8: Tempat dan Transportasi',
        'subtitle': 'Tempat umum, arah navigasi, kendaraan, dan situasi darurat',
        'desc': 'Stage 1 sampai 4 mengajarkan tempat umum (sekolah, rumah sakit, pasar), arah (kiri, kanan, lurus), kendaraan, dan benda di sekitar. Stage 5 dan 6 melatih menanyakan lokasi dan jalan, stage 7 melatih membeli tiket atau naik angkutan, stage 8 melatih situasi darurat sederhana seperti meminta bantuan, stage 9 mengulas, dan stage 10 adalah ujian bertanya arah di kota fiktif.',
        'reward_xp': 170,
        'reward_coins': 75,
        'icon': '🚗',
        'color': '#2B70C9', # Duolingo Sapphire Blue
        'stages_count': 10
    },
    {
        'id': 9,
        'title': 'Level 9: Perasaan dan Ekspresi',
        'subtitle': 'Ekspresi wajah, emosi, intensitas, dan tata bahasa isyarat',
        'desc': 'Level ini menekankan ekspresi wajah dan gerakan tubuh yang menjadi bagian dari tata bahasa isyarat. Stage 1 sampai 4 mengajarkan senang, sedih, marah, dan takut. Stage 5 mengajarkan lelah, sakit, dan bingung, stage 6 melatih kalimat tanya dan negasi lewat ekspresi, stage 7 melatih intensitas perasaan, stage 8 melatih menyampaikan perasaan dalam kalimat, stage 9 mengulas, dan stage 10 adalah ujian membaca ekspresi dari video.',
        'reward_xp': 180,
        'reward_coins': 80,
        'icon': '🎭',
        'color': '#FF86D0', # Duolingo Flamingo Pink
        'stages_count': 10
    },
    {
        'id': 10,
        'title': 'Level 10: Percakapan Utuh & Kelulusan',
        'subtitle': 'Percakapan natural, cerita pengalaman, dan sertifikat',
        'desc': 'Pemain menggabungkan seluruh materi. Stage 1 sampai 3 berupa percakapan singkat di rumah, sekolah, dan tempat umum. Stage 4 sampai 6 melatih memahami video percakapan dengan kecepatan normal, stage 7 dan 8 melatih membalas percakapan lewat kamera, stage 9 adalah tantangan bercerita pengalaman, dan stage 10 adalah ujian akhir berupa percakapan bebas dengan karakter, yang membuat pemain lulus dan mendapat sertifikat digital.',
        'reward_xp': 250,
        'reward_coins': 120,
        'icon': '🎓',
        'color': '#58CC02', # Grand Master Green
        'stages_count': 10
    }
]

# 4. DATABASE 100 STAGE LENGKAP (10 Stage per Level)
def build_all_stages():
    stages = {}

    # === LEVEL 1: ALFABET BISINDO ===
    l1_data = [
        ('1.1', 1, 1, 'Stage 1: Pengenalan Huruf A–E', 'Mengenal huruf A, B, C, D, E lewat gerakan tangan', 'alphabet', ['A', 'B', 'C', 'D', 'E'], ['A', 'B', 'C', 'D', 'E']),
        ('1.2', 1, 2, 'Stage 2: Pengenalan Huruf F–J', 'Mengenal huruf F, G, H, I, J dan posisi kontak jari', 'alphabet', ['F', 'G', 'H', 'I', 'J'], ['F', 'G', 'H', 'I', 'J']),
        ('1.3', 1, 3, 'Stage 3: Pengenalan Huruf K–O', 'Mengenal huruf K, L, M, N, O dengan telapak dan jari', 'alphabet', ['K', 'L', 'M', 'N', 'O'], ['K', 'L', 'M', 'N', 'O']),
        ('1.4', 1, 4, 'Stage 4: Pengenalan Huruf P–T', 'Mengenal huruf P, Q, R, S, T isyarat dua tangan', 'alphabet', ['P', 'Q', 'R', 'S', 'T'], ['P', 'Q', 'R', 'S', 'T']),
        ('1.5', 1, 5, 'Stage 5: Pengenalan Huruf U–Z', 'Mengenal huruf U, V, W, X, Y, Z dan liukan di udara', 'alphabet', ['U', 'V', 'W', 'X', 'Y', 'Z'], ['U', 'V', 'W', 'X', 'Y', 'Z']),
        ('1.6', 1, 6, 'Stage 6: Tebak Huruf dari Isyarat Visual', 'Melatih kecepatan mengenali huruf dari deskripsi visual', 'quiz', ['A', 'C', 'I', 'L', 'O', 'S', 'V', 'Y'], ['A', 'I', 'L', 'S', 'Y']),
        ('1.7', 1, 7, 'Stage 7: Mencocokkan Huruf & Bentuk Tangan', 'Menjodohkan bentuk tangan dengan abjad yang benar', 'quiz', ['B', 'D', 'E', 'H', 'M', 'P', 'R', 'U'], ['B', 'D', 'P', 'U']),
        ('1.8', 1, 8, 'Stage 8: Tantangan Mengeja Nama Pendek (Fingerspelling)', 'Menyusun konfigurasi isyarat kata nama pendek', 'spell_name', ['B', 'U', 'D', 'I'], ['B', 'U', 'D', 'I']),
        ('1.9', 1, 9, 'Stage 9: Ulasan Seluruh Huruf A–Z', 'Ulasan komprehensif menguji ingatan 26 abjad', 'quiz', list(ALL_LETTERS.keys())[:12], ['A', 'E', 'I', 'O', 'U']),
        ('1.10', 1, 10, 'Stage 10: Ujian Akhir: Eja Nama Sendiri (Fingerspelling)', 'Tantangan kelulusan: Rekonstruksi isyarat nama Anda sendiri!', 'spell_own_name', [], [])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l1_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 25 + snum * 3, 'coins': 8 + snum
        }

    # === LEVEL 2: ANGKA DAN BILANGAN ===
    l2_data = [
        ('2.1', 2, 1, 'Stage 1: Angka 1–10', 'Belajar isyarat angka dasar 1 sampai 10', 'vocab', ['ANGKA_1', 'ANGKA_2', 'ANGKA_3', 'ANGKA_4', 'ANGKA_5', 'ANGKA_10'], ['A', 'B', 'C']),
        ('2.2', 2, 2, 'Stage 2: Angka 11–20', 'Belajar angka belasan dan pola gerakannya', 'vocab', ['ANGKA_10', 'PULUHAN'], ['D', 'E', 'F']),
        ('2.3', 2, 3, 'Stage 3: Bilangan Puluhan (20, 30..)', 'Isyarat puluhan dari video angka 20 hingga 50', 'vocab', ['PULUHAN', 'ANGKA_30', 'ANGKA_40', 'ANGKA_50'], ['G', 'H', 'I']),
        ('2.4', 2, 4, 'Stage 4: Bilangan Ratusan (100, 200..)', 'Isyarat ratusan dari video angka 100 hingga 500', 'vocab', ['RATUSAN', 'ANGKA_200', 'ANGKA_300', 'ANGKA_400', 'ANGKA_500'], ['J', 'K', 'L']),
        ('2.5', 2, 5, 'Stage 5: Menebak Angka dari Isyarat', 'Kuis interaktif menebak angka dari bentuk jari', 'quiz', ['ANGKA_1', 'ANGKA_2', 'ANGKA_5', 'ANGKA_10'], ['M', 'N', 'O']),
        ('2.6', 2, 6, 'Stage 6: Menyebutkan Jumlah Benda', 'Latihan menghitung jumlah objek dengan isyarat', 'quiz', ['ANGKA_2', 'ANGKA_3', 'ANGKA_4', 'ANGKA_5'], ['P', 'Q', 'R']),
        ('2.7', 2, 7, 'Stage 7: Usia & Nomor Telepon', 'Mengeja nomor telepon dan menyatakan umur', 'vocab', ['ANGKA_1', 'ANGKA_5', 'PULUHAN'], ['S', 'T', 'U']),
        ('2.8', 2, 8, 'Stage 8: Transaksi Uang & Harga', 'Membicarakan harga belanja dan nominal rupiah', 'vocab', ['RATUSAN', 'PULUHAN'], ['V', 'W', 'X']),
        ('2.9', 2, 9, 'Stage 9: Ulasan Angka & Bilangan', 'Ulasan menyeluruh angka dan operasi hitung dasar', 'quiz', ['ANGKA_1', 'ANGKA_5', 'ANGKA_10', 'RATUSAN'], ['Y', 'Z', 'A']),
        ('2.10', 2, 10, 'Stage 10: Ujian Rekonstruksi Berhitung Isyarat', 'Menyusun isyarat hasil operasi hitung matematika', 'spell_name', ['S', 'A', 'T', 'U'], ['S', 'A', 'T', 'U'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l2_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 28 + snum * 3, 'coins': 9 + snum
        }

    # === LEVEL 3: SALAM DAN PERKENALAN ===
    l3_data = [
        ('3.1', 3, 1, 'Stage 1: Halo & Sapaan Waktu', 'Isyarat Halo, Selamat Pagi, Siang, dan Malam', 'vocab', ['HALO', 'SELAMAT_PAGI', 'SELAMAT_SIANG', 'SELAMAT_MALAM'], ['H', 'A', 'L', 'O']),
        ('3.2', 3, 2, 'Stage 2: Terima Kasih & Maaf', 'Isyarat sopan santun harian yang esensial', 'vocab', ['TERIMA_KASIH', 'MAAF'], ['M', 'A', 'A', 'F']),
        ('3.3', 3, 3, 'Stage 3: Menyebutkan Nama Sendiri', 'Cara mengenalkan nama dengan percaya diri', 'vocab', ['NAMA_SAYA', 'HALO'], ['N', 'A', 'M', 'A']),
        ('3.4', 3, 4, 'Stage 4: Menanyakan & Menyebutkan Asal', 'Menanyakan asal kota lawan bicara', 'vocab', ['ASAL_DAERAH'], ['A', 'S', 'A', 'L']),
        ('3.5', 3, 5, 'Stage 5: Tata Krama (Permisi & Tolong)', 'Etika sopan santun dalam budaya Tuli', 'vocab', ['TERIMA_KASIH', 'MAAF'], ['T', 'O', 'L', 'O']),
        ('3.6', 3, 6, 'Stage 6: Perkenalan Diri Singkat', 'Menyusun kalimat sapaan dan perkenalan lengkap', 'quiz', ['HALO', 'NAMA_SAYA', 'ASAL_DAERAH'], ['H', 'A', 'I']),
        ('3.7', 3, 7, 'Stage 7: Dialog Sapaan Santai', 'Simulasi bertegur sapa dengan teman baru', 'quiz', ['SELAMAT_PAGI', 'HALO', 'TERIMA_KASIH'], ['P', 'A', 'G', 'I']),
        ('3.8', 3, 8, 'Stage 8: Respon Cepat Sapaan', 'Latihan merespon salam secara cepat dan tepat', 'quiz', ['MAAF', 'TERIMA_KASIH'], ['S', 'I', 'A', 'P']),
        ('3.9', 3, 9, 'Stage 9: Ulasan Salam & Perkenalan', 'Menguji seluruh ungkapan salam dan perkenalan', 'quiz', ['HALO', 'SELAMAT_MALAM', 'TERIMA_KASIH', 'MAAF'], ['O', 'K', 'E']),
        ('3.10', 3, 10, 'Stage 10: Ujian Dialog Perkenalan Isyarat', 'Peragakan sapaan & susun konfigurasi isyarat nama!', 'spell_name', ['H', 'A', 'L', 'O'], ['H', 'A', 'L', 'O'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l3_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 30 + snum * 3, 'coins': 10 + snum
        }

    # === LEVEL 4: KELUARGA DAN ORANG TERDEKAT ===
    l4_data = [
        ('4.1', 4, 1, 'Stage 1: Keluarga Inti (Ayah, Ibu, Kakak, Adik)', 'Zona atas dahi (pria) vs bawah dagu (wanita)', 'vocab', ['AYAH', 'IBU', 'KAKAK', 'ADIK'], ['A', 'Y', 'A', 'H']),
        ('4.2', 4, 2, 'Stage 2: Keluarga Besar (Kakek & Nenek)', 'Mengenal sebutan kakek dan nenek dari video peragaan', 'vocab', ['KAKEK', 'NENEK', 'AYAH', 'IBU'], ['I', 'B', 'U']),
        ('4.3', 4, 3, 'Stage 3: Teman, Sahabat, dan Guru', 'Isyarat orang-orang terdekat di kehidupan sehari-hari', 'vocab', ['TEMAN', 'SAHABAT', 'GURU'], ['G', 'U', 'R', 'U']),
        ('4.4', 4, 4, 'Stage 4: Menyebutkan Anggota Keluarga Sendiri', 'Latihan bercerita tentang ayah dan ibu', 'quiz', ['AYAH', 'IBU', 'KAKAK'], ['K', 'A', 'K', 'A']),
        ('4.5', 4, 5, 'Stage 5: Menanyakan Jumlah Saudara', 'Menanyakan berapa kakak atau adik yang dimiliki', 'quiz', ['ADIK', 'KAKAK'], ['A', 'D', 'I', 'K']),
        ('4.6', 4, 6, 'Stage 6: Profesi & Pekerjaan Keluarga', 'Membicarakan pekerjaan orang tua dengan isyarat', 'vocab', ['GURU'], ['K', 'E', 'R', 'J']),
        ('4.7', 4, 7, 'Stage 7: Hubungan & Rasa Sayang Keluarga', 'Mengungkapkan kedekatan dengan sahabat dan keluarga', 'quiz', ['TEMAN', 'AYAH', 'IBU'], ['S', 'U', 'K', 'A']),
        ('4.8', 4, 8, 'Stage 8: Deskripsi Keluarga Sederhana', 'Menyusun kalimat tentang anggota keluarga', 'quiz', ['AYAH', 'IBU', 'TEMAN'], ['B', 'A', 'I', 'K']),
        ('4.9', 4, 9, 'Stage 9: Ulasan Anggota Keluarga', 'Ulasan komprehensif seluruh anggota keluarga', 'quiz', ['AYAH', 'IBU', 'KAKAK', 'ADIK', 'TEMAN'], ['K', 'I', 'T', 'A']),
        ('4.10', 4, 10, 'Stage 10: Ujian Rekonstruksi Silsilah Keluarga', 'Eja dan susun konfigurasi silsilah keluarga!', 'spell_name', ['A', 'Y', 'A', 'H'], ['A', 'Y', 'A', 'H'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l4_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 32 + snum * 3, 'coins': 10 + snum
        }

    # === LEVEL 5: AKTIVITAS SEHARI-HARI ===
    l5_data = [
        ('5.1', 5, 1, 'Stage 1: Makan dan Minum', 'Isyarat kebutuhan pokok sehari-hari', 'vocab', ['MAKAN', 'MINUM'], ['M', 'A', 'K', 'A']),
        ('5.2', 5, 2, 'Stage 2: Tidur dan Bangun', 'Isyarat siklus istirahat tidur dan bangun pagi', 'vocab', ['TIDUR', 'BANGUN'], ['T', 'I', 'D', 'U']),
        ('5.3', 5, 3, 'Stage 3: Mandi dan Berpakaian', 'Aktivitas kebersihan diri di pagi hari', 'vocab', ['TIDUR', 'MAKAN'], ['P', 'A', 'G', 'I']),
        ('5.4', 5, 4, 'Stage 4: Belajar dan Bekerja', 'Aktivitas utama di sekolah dan kantor', 'vocab', ['BELAJAR', 'BEKERJA'], ['K', 'E', 'R', 'J']),
        ('5.5', 5, 5, 'Stage 5: Bermain dan Olahraga', 'Isyarat kegemaran dan waktu luang', 'vocab', ['OLAHRAGA'], ['M', 'A', 'I', 'N']),
        ('5.6', 5, 6, 'Stage 6: Menyusun Kalimat (Subjek + Kata Kerja)', 'Pola tata bahasa BISINDO untuk aktivitas', 'quiz', ['MAKAN', 'BELAJAR', 'TIDUR'], ['S', 'A', 'Y', 'A']),
        ('5.7', 5, 7, 'Stage 7: Menanyakan Kegiatan Orang Lain', 'Bertanya "Kamu sedang apa?" dengan ekspresi tepat', 'quiz', ['BELAJAR', 'BEKERJA'], ['M', 'A', 'U']),
        ('5.8', 5, 8, 'Stage 8: Menyusun Rutinitas Harian', 'Menghubungkan aktivitas dari pagi hingga malam', 'quiz', ['MAKAN', 'TIDUR', 'BELAJAR'], ['B', 'I', 'S', 'A']),
        ('5.9', 5, 9, 'Stage 9: Ulasan Kata Kerja & Aktivitas', 'Ulasan seluruh kata kerja aktivitas harian', 'quiz', ['MAKAN', 'MINUM', 'TIDUR', 'BELAJAR', 'BEKERJA'], ['H', 'A', 'R', 'I']),
        ('5.10', 5, 10, 'Stage 10: Ujian Isyarat Rutinitas Harian', 'Susun konfigurasi aktivitas harian di simulator!', 'spell_name', ['M', 'A', 'K', 'A', 'N'], ['M', 'A', 'K', 'A', 'N'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l5_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 35 + snum * 3, 'coins': 11 + snum
        }

    # === LEVEL 6: MAKANAN DAN MINUMAN ===
    l6_data = [
        ('6.1', 6, 1, 'Stage 1: Makanan Pokok (Nasi, Roti, Mie)', 'Isyarat makanan utama masyarakat Indonesia', 'vocab', ['NASI'], ['N', 'A', 'S', 'I']),
        ('6.2', 6, 2, 'Stage 2: Lauk Pauk (Ayam, Ikan, Telur)', 'Isyarat lauk pauk sumber protein', 'vocab', ['NASI'], ['I', 'K', 'A', 'N']),
        ('6.3', 6, 3, 'Stage 3: Buah dan Sayur-Mayur', 'Mengenal isyarat buah segar dan sayuran', 'vocab', ['MANIS'], ['E', 'N', 'A', 'K']),
        ('6.4', 6, 4, 'Stage 4: Minuman (Air, Kopi, Teh, Susu)', 'Isyarat air mineral, kopi panas, dan teh', 'vocab', ['AIR', 'KOPI'], ['K', 'O', 'P', 'I']),
        ('6.5', 6, 5, 'Stage 5: Sensasi Rasa (Manis, Asin, Pedas)', 'Ekspresi wajah saat merasakan pedas & manis', 'vocab', ['MANIS', 'PEDAS'], ['M', 'A', 'N', 'I']),
        ('6.6', 6, 6, 'Stage 6: Menyatakan Suka atau Tidak Suka', 'Mengungkapkan preferensi kuliner favorit', 'quiz', ['MANIS', 'PEDAS', 'KOPI'], ['S', 'U', 'K', 'A']),
        ('6.7', 6, 7, 'Stage 7: Memesan Makanan di Menu', 'Tata cara memesan hidangan dengan sopan', 'vocab', ['PESAN_MAKAN'], ['M', 'A', 'U']),
        ('6.8', 6, 8, 'Stage 8: Percakapan di Warung / Restoran', 'Dialog interaktif memesan makan siang', 'quiz', ['NASI', 'AIR', 'PESAN_MAKAN'], ['M', 'I', 'N', 'U']),
        ('6.9', 6, 9, 'Stage 9: Ulasan Makanan dan Minuman', 'Ulasan lengkap menu kuliner dan aneka rasa', 'quiz', ['NASI', 'AIR', 'KOPI', 'PEDAS'], ['E', 'N', 'A', 'K']),
        ('6.10', 6, 10, 'Stage 10: Ujian Simulasi Pesan Menu Restoran', 'Susun konfigurasi pesanan favoritmu di simulator!', 'spell_name', ['K', 'O', 'P', 'I'], ['K', 'O', 'P', 'I'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l6_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 38 + snum * 3, 'coins': 12 + snum
        }

    # === LEVEL 7: WAKTU, HARI, DAN CUACA ===
    l7_data = [
        ('7.1', 7, 1, 'Stage 1: Nama-Nama Hari (Senin - Minggu)', 'Pola pembentukan 7 nama hari dalam BISINDO', 'vocab', ['SENIN', 'SELASA', 'RABU', 'KAMIS', 'JUMAT', 'SABTU', 'MINGGU'], ['S', 'E', 'N', 'I']),
        ('7.2', 7, 2, 'Stage 2: Nama Bulan dan Musim', 'Isyarat pergantian bulan dan musim', 'vocab', ['SENIN'], ['B', 'U', 'L', 'A']),
        ('7.3', 7, 3, 'Stage 3: Jam & Pembagian Waktu (Pagi - Malam)', 'Menyatakan jam dan waktu pertemuan', 'vocab', ['HARI_INI'], ['J', 'A', 'M']),
        ('7.4', 7, 4, 'Stage 4: Kemarin, Hari Ini, dan Besok', 'Garis waktu: maju (depan) vs lampau (belakang)', 'vocab', ['HARI_INI', 'BESOK', 'KEMARIN'], ['H', 'A', 'R', 'I']),
        ('7.5', 7, 5, 'Stage 5: Kondisi Cuaca (Hujan & Panas)', 'Menggambarkan kondisi cuaca hujan dan panas', 'vocab', ['HUJAN', 'PANAS'], ['H', 'U', 'J', 'A']),
        ('7.6', 7, 6, 'Stage 6: Menanyakan & Menjawab Jam', 'Dialog singkat menanyakan waktu sekarang', 'quiz', ['HARI_INI', 'SENIN'], ['W', 'A', 'K', 'T']),
        ('7.7', 7, 7, 'Stage 7: Membuat Janji Temu', 'Menyepakati hari dan jam bertemu teman', 'vocab', ['JANJI_TEMU', 'BESOK'], ['J', 'A', 'N', 'J']),
        ('7.8', 7, 8, 'Stage 8: Membicarakan Rencana Akhir Pekan', 'Merencanakan liburan dan aktivitas santai', 'quiz', ['BESOK', 'SENIN', 'HUJAN'], ['B', 'E', 'S', 'O']),
        ('7.9', 7, 9, 'Stage 9: Ulasan Waktu, Hari, dan Cuaca', 'Ulasan lengkap sistem kalender dan jam', 'quiz', ['SENIN', 'BESOK', 'KEMARIN', 'HUJAN'], ['L', 'U', 'S', 'A']),
        ('7.10', 7, 10, 'Stage 10: Ujian Konfirmasi Janji Temu', 'Susun konfigurasi janji temu dan waktu di simulator!', 'spell_name', ['H', 'A', 'R', 'I'], ['H', 'A', 'R', 'I'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l7_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 40 + snum * 3, 'coins': 12 + snum
        }

    # === LEVEL 8: TEMPAT DAN TRANSPORTASI ===
    l8_data = [
        ('8.1', 8, 1, 'Stage 1: Tempat Umum (Sekolah, RS, Pasar)', 'Mengenal lokasi fasilitas publik penting', 'vocab', ['RUMAH', 'SEKOLAH'], ['K', 'O', 'T', 'A']),
        ('8.2', 8, 2, 'Stage 2: Petunjuk Arah (Kiri, Kanan, Lurus)', 'Orientasi spasial navigasi jalan raya', 'vocab', ['KIRI', 'KANAN', 'LURUS'], ['K', 'I', 'R', 'I']),
        ('8.3', 8, 3, 'Stage 3: Kendaraan (Bus, Mobil, Motor)', 'Isyarat moda transportasi bus, mobil, dan motor', 'vocab', ['BUS', 'MOBIL', 'MOTOR'], ['M', 'O', 'B', 'I']),
        ('8.4', 8, 4, 'Stage 4: Benda & Rambu di Sekitar Jalan', 'Memperhatikan tanda lalu lintas dan jalan', 'quiz', ['KIRI', 'KANAN', 'LURUS'], ['J', 'A', 'L', 'A']),
        ('8.5', 8, 5, 'Stage 5: Menanyakan Lokasi dan Jalan', 'Cara bertanya arah kepada warga lokal', 'quiz', ['RUMAH', 'SEKOLAH', 'KIRI'], ['D', 'I', 'M', 'A']),
        ('8.6', 8, 6, 'Stage 6: Memberi Petunjuk Arah kepada Orang', 'Membimbing orang lain menemukan lokasi', 'quiz', ['KIRI', 'KANAN', 'LURUS'], ['D', 'E', 'K', 'A']),
        ('8.7', 8, 7, 'Stage 7: Membeli Tiket & Naik Angkutan', 'Percakapan saat bepergian dengan transportasi', 'quiz', ['SEKOLAH', 'RUMAH'], ['P', 'E', 'R', 'G']),
        ('8.8', 8, 8, 'Stage 8: Situasi Darurat & Minta Bantuan', 'Isyarat penting saat membutuhkan pertolongan cepat', 'vocab', ['TOLONG'], ['T', 'O', 'L', 'O']),
        ('8.9', 8, 9, 'Stage 9: Ulasan Tempat & Transportasi', 'Ulasan lengkap rute perjalanan dan tempat', 'quiz', ['RUMAH', 'SEKOLAH', 'KIRI', 'KANAN', 'TOLONG'], ['A', 'R', 'A', 'H']),
        ('8.10', 8, 10, 'Stage 10: Ujian Rute & Navigasi Kota Fiktif', 'Susun petunjuk arah di simulator isyarat!', 'spell_name', ['K', 'I', 'R', 'I'], ['K', 'I', 'R', 'I'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l8_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 42 + snum * 3, 'coins': 13 + snum
        }

    # === LEVEL 9: PERASAAN DAN EKSPRESI ===
    l9_data = [
        ('9.1', 9, 1, 'Stage 1: Perasaan Dasar (Senang & Sedih)', 'Pentingnya ekspresi wajah dalam tata bahasa isyarat', 'vocab', ['SENANG', 'SEDIH'], ['S', 'E', 'N', 'A']),
        ('9.2', 9, 2, 'Stage 2: Perasaan Intens (Marah & Takut)', 'Alis mengerut dan mata waspada', 'vocab', ['MARAH', 'TAKUT'], ['T', 'A', 'K', 'U']),
        ('9.3', 9, 3, 'Stage 3: Kondisi Fisik (Lelah, Sakit, Bingung)', 'Menyampaikan kondisi tubuh saat kurang fit', 'vocab', ['SEDIH', 'TAKUT'], ['L', 'E', 'L', 'A']),
        ('9.4', 9, 4, 'Stage 4: Kalimat Tanya & Negasi via Wajah', 'Anggukan, gelengan kepala, dan tarikan alis', 'quiz', ['SENANG', 'MARAH'], ['T', 'I', 'D', 'A']),
        ('9.5', 9, 5, 'Stage 5: Intensitas Perasaan (Sangat / Sedikit)', 'Gerakan lambat vs cepat menentukan intensitas', 'quiz', ['SENANG', 'SEDIH'], ['B', 'A', 'N', 'G']),
        ('9.6', 9, 6, 'Stage 6: Menyampaikan Perasaan dalam Kalimat', 'Bercerita "Hari ini saya sangat senang karena.."', 'quiz', ['SENANG', 'SEDIH', 'MARAH'], ['H', 'A', 'T', 'I']),
        ('9.7', 9, 7, 'Stage 7: Empati & Menghibur Teman Berduka', 'Menenangkan sahabat yang sedang bersedih', 'quiz', ['SEDIH', 'SENANG'], ['S', 'A', 'B', 'A']),
        ('9.8', 9, 8, 'Stage 8: Dialog Emosional Mendalam', 'Mengekspresikan rasa syukur dan kebahagiaan', 'quiz', ['SENANG', 'TAKUT'], ['T', 'E', 'N', 'A']),
        ('9.9', 9, 9, 'Stage 9: Ulasan Perasaan & Ekspresi Wajah', 'Ulasan lengkap integrasi tangan dan ekspresi wajah', 'quiz', ['SENANG', 'SEDIH', 'MARAH', 'TAKUT'], ['J', 'I', 'W', 'A']),
        ('9.10', 9, 10, 'Stage 10: Ujian Rekonstruksi Isyarat Emosi', 'Susun konfigurasi isyarat emosi di simulator!', 'spell_name', ['S', 'E', 'N', 'A', 'N', 'G'], ['S', 'E', 'N', 'A', 'N', 'G'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l9_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 45 + snum * 3, 'coins': 14 + snum
        }

    # === LEVEL 10: PERCAKAPAN UTUH & KELULUSAN ===
    l10_data = [
        ('10.1', 10, 1, 'Stage 1: Percakapan Singkat di Rumah', 'Kombinasi salam, keluarga, dan aktivitas rumah', 'vocab', ['APA_KABAR', 'HALO'], ['R', 'U', 'M', 'A']),
        ('10.2', 10, 2, 'Stage 2: Percakapan Singkat di Sekolah/Kampus', 'Dialog belajar bersama dan membuat janji temu', 'vocab', ['SENANG_BERTEMU'], ['K', 'A', 'M', 'P']),
        ('10.3', 10, 3, 'Stage 3: Percakapan di Tempat Umum', 'Berinteraksi di restoran, pasar, dan transportasi', 'vocab', ['SAMPAI_JUMPA'], ['P', 'A', 'S', 'A']),
        ('10.4', 10, 4, 'Stage 4: Memahami Isyarat Kecepatan Normal (1)', 'Melatih penglihatan membaca isyarat yang lancar', 'quiz', ['APA_KABAR', 'SENANG_BERTEMU'], ['F', 'A', 'S', 'I']),
        ('10.5', 10, 5, 'Stage 5: Memahami Isyarat Kecepatan Normal (2)', 'Menangkap pesan cerita dari penutur asli Tuli', 'quiz', ['SENANG_BERTEMU', 'SAMPAI_JUMPA'], ['P', 'A', 'H', 'A']),
        ('10.6', 10, 6, 'Stage 6: Tanya Jawab Spontan', 'Memberikan jawaban cepat tanpa ragu', 'quiz', ['APA_KABAR', 'HALO', 'SAMPAI_JUMPA'], ['T', 'E', 'P', 'A']),
        ('10.7', 10, 7, 'Stage 7: Rekonstruksi Dialog Isyarat (Bagian 1)', 'Menyusun respon dialog menyapa teman di simulator', 'spell_name', ['H', 'A', 'L', 'O'], ['H', 'A', 'L', 'O']),
        ('10.8', 10, 8, 'Stage 8: Rekonstruksi Dialog Isyarat (Bagian 2)', 'Menyusun respon pertanyaan aktivitas di simulator', 'spell_name', ['B', 'A', 'I', 'K'], ['B', 'A', 'I', 'K']),
        ('10.9', 10, 9, 'Stage 9: Tantangan Cerita Pengalaman Bebas', 'Ulasan paripurna merangkum 10 level pembelajaran', 'quiz', ['APA_KABAR', 'SENANG_BERTEMU', 'SAMPAI_JUMPA'], ['L', 'U', 'L', 'U']),
        ('10.10', 10, 10, 'Stage 10: Ujian Akhir & SERTIFIKAT KELULUSAN!', 'Kelulusan Akbar DuoBISINDO & Klaim Sertifikat!', 'certificate', ['B', 'I', 'S', 'I', 'N', 'D', 'O'], ['B', 'I', 'S', 'I', 'N', 'D', 'O'])
    ]
    for sid, lid, snum, title, sub, stype, items, cam_targets in l10_data:
        stages[sid] = {
            'id': sid, 'level_id': lid, 'stage_num': snum, 'title': title, 'subtitle': sub,
            'type': stype, 'items': items, 'camera_targets': cam_targets, 'xp': 50 + snum * 4, 'coins': 15 + snum * 2
        }

    return stages

STAGES = build_all_stages()

def get_stages_for_level(level_id):
    stages = [v for k, v in STAGES.items() if v['level_id'] == level_id]
    stages.sort(key=lambda x: x['stage_num'])
    return stages

def get_stage(stage_id):
    return STAGES.get(str(stage_id))

# Kompatibilitas mundur
LESSONS = STAGES

# 5. GENERATOR SOAL KUIS LATIHAN TERBIMBING
def buat_sesi_soal(stage_id):
    stage = STAGES.get(stage_id)
    if not stage:
        return []

    stype = stage.get('type', 'alphabet')
    items = stage.get('items', [])
    questions = []

    if stype in ['alphabet', 'quiz'] and items and items[0] in ALL_LETTERS:
        # Soal berbasis Abjad (Level 1)
        for char in items:
            if char not in ALL_LETTERS:
                continue
            info = ALL_LETTERS[char]
            other_chars = [c for c in ALL_LETTERS.keys() if c != char]
            wrong_chars = random.sample(other_chars, 3)

            # Tipe 1: Pilih Huruf
            choices1 = [char] + wrong_chars
            random.shuffle(choices1)
            questions.append({
                'type': 'pilih_huruf',
                'prompt': f"Perhatikan video / petunjuk isyarat berikut! Ini merupakan huruf apa?",
                'clue': f"💡 Tips: {info['tips']}\n(Kategori: {info['category']})",
                'video_key': char,
                'target': char,
                'choices': choices1,
                'explanation': f"Benar! Huruf {char}: {info['desc']}"
            })

            # Tipe 2: Pilih Bentuk Tangan
            wrong_descs = [ALL_LETTERS[c]['desc'] for c in wrong_chars[:2]]
            choices2 = [info['desc']] + wrong_descs
            random.shuffle(choices2)
            questions.append({
                'type': 'pilih_deskripsi',
                'prompt': f"Bagaimanakah bentuk isyarat tangan untuk Huruf '{char}'?",
                'clue': f"Target: Huruf {char} ({info['category']})",
                'target': info['desc'],
                'choices': choices2,
                'explanation': f"Tepat sekali! {info['tips']}"
            })

    elif items and items[0] in VOCAB_DATA:
        # Soal berbasis Kosakata & Ungkapan Tematik (Level 2 - 10)
        vocab_keys = [k for k in items if k in VOCAB_DATA]
        # Jika stage hanya punya 1 item (menghasilkan 2 soal), lengkapi dengan ulasan kategori sejenis hingga minimal 2 item (4 soal)
        if len(vocab_keys) < 2 and vocab_keys:
            primary_cat = VOCAB_DATA[vocab_keys[0]].get('cat')
            same_cat = [k for k, v in VOCAB_DATA.items() if k not in vocab_keys and v.get('cat') == primary_cat]
            other_cat = [k for k in VOCAB_DATA.keys() if k not in vocab_keys and k not in same_cat]
            extra_pool = same_cat if same_cat else other_cat
            if extra_pool:
                vocab_keys.append(random.choice(extra_pool))

        for vkey in vocab_keys:
            vinfo = VOCAB_DATA[vkey]
            other_keys = [k for k in VOCAB_DATA.keys() if k != vkey]
            wrong_keys = random.sample(other_keys, min(3, len(other_keys)))

            # Tipe 1: Tebak Kata Isyarat
            choices1 = [vinfo['title']] + [VOCAB_DATA[k]['title'] for k in wrong_keys]
            random.shuffle(choices1)
            questions.append({
                'type': 'pilih_kata',
                'prompt': f"Perhatikan video / gerakan isyarat berikut! Apa artinya?",
                'clue': f"💡 Gerakan: {vinfo['desc']}\nTips: {vinfo['tips']}",
                'video_key': vkey,
                'target': vinfo['title'],
                'choices': choices1,
                'explanation': f"Tepat! Gerakan tersebut merupakan isyarat untuk '{vinfo['title']}'."
            })

            # Tipe 2: Pilih Gerakan yang Benar
            wrong_descs = [VOCAB_DATA[k]['desc'] for k in wrong_keys[:2]]
            choices2 = [vinfo['desc']] + wrong_descs
            random.shuffle(choices2)
            questions.append({
                'type': 'pilih_gerakan',
                'prompt': f"Bagaimanakah cara memperagakan isyarat '{vinfo['title']}'?",
                'clue': f"Kategori: {vinfo['cat']}",
                'target': vinfo['desc'],
                'choices': choices2,
                'explanation': f"Benar sekali! {vinfo['tips']}"
            })

    else:
        # Fallback soal campuran abjad
        chars = ['A', 'B', 'I', 'L', 'S', 'U']
        for c in chars[:4]:
            info = ALL_LETTERS[c]
            wrong = random.sample([x for x in ALL_LETTERS.keys() if x != c], 3)
            choices = [c] + wrong
            random.shuffle(choices)
            questions.append({
                'type': 'pilih_huruf',
                'prompt': f"Manakah huruf untuk isyarat berikut?",
                'clue': f"💡 {info['desc']}",
                'target': c,
                'choices': choices,
                'explanation': f"Benar! {info['tips']}"
            })

    random.shuffle(questions)
    return questions[:7]

# 6. SHOP ITEMS & ACHIEVEMENTS
SHOP_ITEMS = {
    'hint': {
        'name': 'Super Hint',
        'icon': '💡',
        'price': 20,
        'desc': 'Menampilkan bocoran konfigurasi jari & tips isyarat saat latihan simulator.',
        'tag': 'Bantuan Isyarat'
    },
    'time_extender': {
        'name': 'Ekstra Waktu (+15s)',
        'icon': '⏱️',
        'price': 30,
        'desc': 'Menambah waktu 15 detik jika waktu tes hampir habis.',
        'tag': 'Waktu'
    },
    'double_coin': {
        'name': 'Double Reward (2x)',
        'icon': '💰',
        'price': 40,
        'desc': 'Menggandakan XP dan Koin yang diperoleh pada 1 stage/level berikutnya.',
        'tag': 'Booster'
    },
    'streak_freeze': {
        'name': 'Streak Freeze',
        'icon': '🛡️',
        'price': 50,
        'desc': 'Melindungi streak Anda agar tidak hangus meski tidak berlatih.',
        'tag': 'Pelindung'
    },
    'extra_life': {
        'name': 'Extra Life (Nyawa)',
        'icon': '💖',
        'price': 25,
        'desc': 'Memulihkan 1 nyawa jika kehabisan waktu saat latihan/tes.',
        'tag': 'Survival'
    }
}

ACHIEVEMENTS = {
    'first_sign': {
        'name': 'Langkah Pertama',
        'desc': 'Selesaikan stage pertamamu di DuoBasindo!',
        'icon': '🎓',
        'reward_coins': 25
    },
    'streak_3': {
        'name': 'Api Semangat',
        'desc': 'Capai streak minimal 3 hari/sesi beruntun.',
        'icon': '🔥',
        'reward_coins': 35
    },
    'diligent_student': {
        'name': 'Murid Teladan',
        'desc': 'Selesaikan minimal 5 stage pembelajaran bertahap.',
        'icon': '📚',
        'reward_coins': 40
    },
    'perfect_lesson': {
        'name': 'Tanpa Salah (Perfect)',
        'desc': 'Selesaikan 1 stage kuis tanpa satu pun kesalahan!',
        'icon': '🌟',
        'reward_coins': 30
    },
    'camera_master': {
        'name': 'Master Simulator Isyarat',
        'desc': 'Selesaikan 3 stage menggunakan simulator isyarat.',
        'icon': '🖐️',
        'reward_coins': 50
    },
    'coin_hunter': {
        'name': 'Pemburu Koin',
        'desc': 'Kumpulkan total 75 koin dari belajar.',
        'icon': '🪙',
        'reward_coins': 40
    },
    'rich_learner': {
        'name': 'Sultan Isyarat',
        'desc': 'Kumpulkan total 200 koin.',
        'icon': '💎',
        'reward_coins': 80
    },
    'shopaholic': {
        'name': 'Pelanggan Setia Toko',
        'desc': 'Beli item pertamamu di Toko Power-Up.',
        'icon': '🛍️',
        'reward_coins': 30
    },
    'level_1_master': {
        'name': 'Ahli Alfabet BISINDO',
        'desc': 'Taklukkan seluruh 10 stage di Level 1 Alfabet!',
        'icon': '🔤',
        'reward_coins': 75
    },
    'grand_master': {
        'name': 'DuoBasindo Graduate Champion',
        'desc': 'Tuntaskan Level 10 & klaim Sertifikat Kelulusan Digital!',
        'icon': '👑',
        'reward_coins': 200
    }
}

# 7. DATA MANAGER CLASS (User Progress, Persistence & Engine)
class DuoDataManager:
    def __init__(self):
        self.local_users = self.load_local_users()
        self.user = self.load_user()
        self.leaderboard = self.get_ranked_leaderboard()
        self.update_streak()

    def load_local_users(self):
        if os.path.exists(LOCAL_USERS_FILE):
            try:
                with open(LOCAL_USERS_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if isinstance(data, dict) and len(data) > 0:
                        return data
            except Exception:
                pass

        # Inisialisasi awal dengan akun lokal mahasiswa tim UPI Kampus Cibiru
        users = {
            'Bayu Ajie Julian': {
                'username': 'Bayu Ajie Julian',
                'nim': '2601877',
                'role': 'Ketua Tim (UPI Cibiru)',
                'avatar': '👑',
                'xp': 280,
                'coins': 190,
                'streak': 5,
                'lives': 5,
                'last_active': datetime.date.today().isoformat(),
                'current_level': 1,
                'completed_levels': [],
                'completed_stages': ['1.1', '1.2'],
                'completed_lessons': ['1.1', '1.2'],
                'unlocked_letters': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'],
                'inventory': {'hint': 3, 'time_extender': 2, 'double_coin': 1, 'streak_freeze': 1, 'extra_life': 2},
                'claimed_achievements': ['first_sign'],
                'stats': {'stages_completed': 2, 'camera_tests_passed': 2, 'perfect_lessons': 1, 'items_bought': 1, 'total_levels_completed': 0}
            },
            'M. Shiddiq Ar Rasyid': {
                'username': 'M. Shiddiq Ar Rasyid',
                'nim': '2608515',
                'role': 'Anggota Tim (UPI Cibiru)',
                'avatar': '🧑‍💻',
                'xp': 210,
                'coins': 140,
                'streak': 4,
                'lives': 5,
                'last_active': datetime.date.today().isoformat(),
                'current_level': 1,
                'completed_levels': [],
                'completed_stages': ['1.1'],
                'completed_lessons': ['1.1'],
                'unlocked_letters': ['A', 'B', 'C', 'D', 'E'],
                'inventory': {'hint': 2, 'time_extender': 1, 'double_coin': 0, 'streak_freeze': 1, 'extra_life': 1},
                'claimed_achievements': ['first_sign'],
                'stats': {'stages_completed': 1, 'camera_tests_passed': 1, 'perfect_lessons': 1, 'items_bought': 0, 'total_levels_completed': 0}
            },
            'Rafly Romadoni': {
                'username': 'Rafly Romadoni',
                'nim': '-',
                'role': 'Anggota Tim (UPI Cibiru)',
                'avatar': '🚀',
                'xp': 175,
                'coins': 110,
                'streak': 3,
                'lives': 4,
                'last_active': datetime.date.today().isoformat(),
                'current_level': 1,
                'completed_levels': [],
                'completed_stages': ['1.1'],
                'completed_lessons': ['1.1'],
                'unlocked_letters': ['A', 'B', 'C', 'D', 'E'],
                'inventory': {'hint': 2, 'time_extender': 1, 'double_coin': 0, 'streak_freeze': 0, 'extra_life': 1},
                'claimed_achievements': ['first_sign'],
                'stats': {'stages_completed': 1, 'camera_tests_passed': 1, 'perfect_lessons': 0, 'items_bought': 0, 'total_levels_completed': 0}
            },
            'Nabil Abinaya Sunarya': {
                'username': 'Nabil Abinaya Sunarya',
                'nim': '2604023',
                'role': 'Anggota Tim (UPI Cibiru)',
                'avatar': '🌟',
                'xp': 150,
                'coins': 95,
                'streak': 2,
                'lives': 5,
                'last_active': datetime.date.today().isoformat(),
                'current_level': 1,
                'completed_levels': [],
                'completed_stages': ['1.1'],
                'completed_lessons': ['1.1'],
                'unlocked_letters': ['A', 'B', 'C', 'D', 'E'],
                'inventory': {'hint': 1, 'time_extender': 1, 'double_coin': 0, 'streak_freeze': 0, 'extra_life': 0},
                'claimed_achievements': [],
                'stats': {'stages_completed': 1, 'camera_tests_passed': 1, 'perfect_lessons': 0, 'items_bought': 0, 'total_levels_completed': 0}
            },
            'Kaysa Sorayya Elfaiza': {
                'username': 'Kaysa Sorayya Elfaiza',
                'nim': '2605823',
                'role': 'Anggota Tim (UPI Cibiru)',
                'avatar': '🦊',
                'xp': 130,
                'coins': 90,
                'streak': 2,
                'lives': 5,
                'last_active': datetime.date.today().isoformat(),
                'current_level': 1,
                'completed_levels': [],
                'completed_stages': [],
                'completed_lessons': [],
                'unlocked_letters': ['A', 'B', 'C', 'D', 'E'],
                'inventory': {'hint': 1, 'time_extender': 0, 'double_coin': 0, 'streak_freeze': 0, 'extra_life': 0},
                'claimed_achievements': [],
                'stats': {'stages_completed': 0, 'camera_tests_passed': 0, 'perfect_lessons': 0, 'items_bought': 0, 'total_levels_completed': 0}
            }
        }
        self.save_local_users(users)
        return users

    def save_local_users(self, users=None):
        if users is not None:
            self.local_users = users
        with open(LOCAL_USERS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.local_users, f, indent=2, ensure_ascii=False)

    def load_user(self):
        active_name = None
        if os.path.exists(USER_FILE):
            try:
                with open(USER_FILE, 'r', encoding='utf-8') as f:
                    u = json.load(f)
                    active_name = u.get('username')
            except Exception:
                pass

        if active_name and active_name in self.local_users:
            self.user = self.local_users[active_name]
        elif 'Bayu Ajie Julian' in self.local_users:
            self.user = self.local_users['Bayu Ajie Julian']
        else:
            first_key = list(self.local_users.keys())[0]
            self.user = self.local_users[first_key]

        # Validasi struktur profil
        if 'completed_stages' not in self.user:
            self.user['completed_stages'] = self.user.get('completed_lessons', [])
        if 'unlocked_letters' not in self.user:
            self.user['unlocked_letters'] = ['A', 'B', 'C', 'D', 'E']
        if 'inventory' not in self.user:
            self.user['inventory'] = {'hint': 2, 'time_extender': 1, 'double_coin': 0, 'streak_freeze': 1, 'extra_life': 1}
        if 'stats' not in self.user:
            self.user['stats'] = {'stages_completed': 0, 'camera_tests_passed': 0, 'perfect_lessons': 0, 'items_bought': 0, 'total_levels_completed': 0}

        # Sinkronkan pencapaian lama ('first_lesson' -> 'first_sign') dan huruf stage alfabet yang sudah lulus
        claimed = self.user.get('claimed_achievements', [])
        if 'first_lesson' in claimed:
            claimed = ['first_sign' if x == 'first_lesson' else x for x in claimed]
            self.user['claimed_achievements'] = list(dict.fromkeys(claimed))
        for sid in self.user.get('completed_stages', []):
            stg = STAGES.get(sid)
            if stg and stg.get('type') == 'alphabet':
                for ch in stg.get('items', []):
                    if ch in ALL_LETTERS and ch not in self.user['unlocked_letters']:
                        self.user['unlocked_letters'].append(ch)
        self.user['lives'] = max(0, int(self.user.get('lives', 5)))

        self.save_user()
        return self.user

    def save_user(self, user=None):
        if user is not None:
            self.user = user
        if 'username' in self.user:
            self.local_users[self.user['username']] = self.user
            self.save_local_users()
        with open(USER_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.user, f, indent=2, ensure_ascii=False)

    def switch_user(self, username):
        if username in self.local_users:
            self.user = self.local_users[username]
            self.update_streak()
            self.save_user()
            return True, f"Berhasil masuk sebagai {username}"
        return False, "Pengguna tidak ditemukan di perangkat ini."

    def create_user(self, username, avatar='🧑‍💻', nim=''):
        username = username.strip()
        if not username:
            return False, "Nama pengguna tidak boleh kosong!"
        if any(k.lower() == username.lower() for k in self.local_users):
            return False, f"Pengguna '{username}' sudah terdaftar di perangkat ini!"

        new_u = {
            'username': username,
            'nim': nim.strip(),
            'role': 'Siswa Lokal',
            'avatar': avatar,
            'xp': 50,
            'coins': 100,
            'streak': 1,
            'lives': 5,
            'last_active': datetime.date.today().isoformat(),
            'current_level': 1,
            'completed_levels': [],
            'completed_stages': [],
            'completed_lessons': [],
            'unlocked_letters': ['A', 'B', 'C', 'D', 'E'],
            'inventory': {
                'hint': 2,
                'time_extender': 1,
                'double_coin': 0,
                'streak_freeze': 1,
                'extra_life': 1
            },
            'claimed_achievements': [],
            'stats': {
                'stages_completed': 0,
                'camera_tests_passed': 0,
                'perfect_lessons': 0,
                'items_bought': 0,
                'total_levels_completed': 0
            }
        }
        self.local_users[username] = new_u
        self.save_local_users()
        self.switch_user(username)
        return True, f"Akun '{username}' berhasil dibuat dan langsung aktif!"

    def delete_user(self, username):
        if len(self.local_users) <= 1:
            return False, "Minimal harus ada satu akun di perangkat."
        if username in self.local_users:
            del self.local_users[username]
            if self.user.get('username') == username:
                self.switch_user(list(self.local_users.keys())[0])
            self.save_local_users()
            return True, f"Akun '{username}' telah dihapus."
        return False, "Pengguna tidak ditemukan."

    def load_leaderboard(self):
        return self.get_ranked_leaderboard()

    def save_leaderboard(self, board=None):
        with open(LEADERBOARD_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.get_ranked_leaderboard(), f, indent=2, ensure_ascii=False)

    def update_streak(self):
        today = datetime.date.today().isoformat()
        last = self.user.get('last_active', today)
        if last != today:
            try:
                last_date = datetime.date.fromisoformat(last)
            except (ValueError, TypeError):
                last_date = datetime.date.today()
            today_date = datetime.date.today()
            diff = (today_date - last_date).days
            if diff == 1:
                self.user['streak'] += 1
            elif diff > 1:
                if self.user.get('inventory', {}).get('streak_freeze', 0) > 0:
                    self.user['inventory']['streak_freeze'] -= 1
                else:
                    self.user['streak'] = 1
            self.user['last_active'] = today
            self.save_user()

    def get_ranked_leaderboard(self):
        sorted_users = sorted(
            self.local_users.values(),
            key=lambda x: (x.get('xp', 0), x.get('streak', 0)),
            reverse=True
        )
        ranked = []
        for idx, u in enumerate(sorted_users):
            is_me = (u.get('username') == self.user.get('username'))
            ranked.append({
                'name': u.get('username', 'Pengguna'),
                'username': u.get('username', 'Pengguna'),
                'xp': u.get('xp', 0),
                'streak': u.get('streak', 1),
                'avatar': u.get('avatar', '🧑‍💻'),
                'role': u.get('role', 'Siswa'),
                'nim': u.get('nim', ''),
                'stages_completed': len(u.get('completed_stages', [])),
                'rank': idx + 1,
                'is_user': is_me
            })
        return ranked

    def complete_stage(self, stage_id, is_perfect=False, use_booster=False, is_camera=False):
        stage = STAGES.get(stage_id)
        if not stage:
            return 0, 0, []

        mult = 2 if use_booster else 1
        earned_xp = stage['xp'] * mult
        earned_coins = stage['coins'] * mult

        self.user['xp'] += earned_xp
        self.user['coins'] += earned_coins

        if stage_id not in self.user.get('completed_stages', []):
            self.user['completed_stages'].append(stage_id)
        if stage_id not in self.user.get('completed_lessons', []):
            self.user['completed_lessons'].append(stage_id)

        # Buka huruf baru jika ada
        new_unlocked = []
        if stage.get('type') == 'alphabet':
            for ch in stage.get('items', []):
                if ch in ALL_LETTERS and ch not in self.user.get('unlocked_letters', []):
                    self.user['unlocked_letters'].append(ch)
                    new_unlocked.append(ch)

        self.user['stats']['stages_completed'] = self.user['stats'].get('stages_completed', 0) + 1
        if is_perfect:
            self.user['stats']['perfect_lessons'] = self.user['stats'].get('perfect_lessons', 0) + 1
        if is_camera:
            self.user['stats']['camera_tests_passed'] = self.user['stats'].get('camera_tests_passed', 0) + 1

        # Cek kelulusan level: jika stage_num == 10 selesai
        lvl_id = stage['level_id']
        if stage['stage_num'] == 10 and lvl_id not in self.user.get('completed_levels', []):
            self.user['completed_levels'].append(lvl_id)
            if self.user['current_level'] <= lvl_id:
                self.user['current_level'] = min(lvl_id + 1, len(LEVELS))
            self.user['stats']['total_levels_completed'] = self.user['stats'].get('total_levels_completed', 0) + 1

        self.save_user()
        self.check_achievements()
        return earned_xp, earned_coins, new_unlocked

    # Kompatibilitas mundur
    def complete_lesson(self, lesson_id, is_perfect=False, use_booster=False):
        return self.complete_stage(lesson_id, is_perfect=is_perfect, use_booster=use_booster)

    def complete_level(self, level_id, use_booster=False):
        level = next((l for l in LEVELS if l['id'] == level_id), None)
        if not level:
            return 0, 0
        mult = 2 if use_booster else 1
        earned_xp = level['reward_xp'] * mult
        earned_coins = level['reward_coins'] * mult
        self.user['xp'] += earned_xp
        self.user['coins'] += earned_coins
        if level_id not in self.user.get('completed_levels', []):
            self.user['completed_levels'].append(level_id)
        if self.user['current_level'] <= level_id:
            self.user['current_level'] = min(level_id + 1, len(LEVELS))
        self.user['stats']['total_levels_completed'] = self.user['stats'].get('total_levels_completed', 0) + 1
        self.save_user()
        self.check_achievements()
        return earned_xp, earned_coins

    def buy_item(self, item_key):
        item = SHOP_ITEMS.get(item_key)
        if not item:
            return False, "Item tidak ditemukan."
        if self.user['coins'] < item['price']:
            return False, "Koin tidak mencukupi!"
        self.user['coins'] -= item['price']
        self.user['inventory'][item_key] = self.user['inventory'].get(item_key, 0) + 1
        self.user['stats']['items_bought'] = self.user['stats'].get('items_bought', 0) + 1
        self.save_user()
        self.check_achievements()
        return True, f"Berhasil membeli {item['name']}!"

    def use_powerup(self, item_key):
        qty = self.user['inventory'].get(item_key, 0)
        if qty > 0:
            self.user['inventory'][item_key] = qty - 1
            self.save_user()
            return True
        return False

    def use_extra_life(self, max_lives=5):
        """Menggunakan item extra_life dari tas untuk memulihkan +1 nyawa."""
        cur = int(self.user.get('lives', 0))
        if cur >= max_lives:
            return False, "Nyawa sudah penuh!"
        if self.use_powerup('extra_life'):
            self.user['lives'] = cur + 1
            self.save_user()
            return True, f"Nyawa bertambah menjadi {self.user['lives']}!"
        return False, "Item Extra Life habis."

    def check_achievements(self):
        new_unlocked = []
        claimed = set(self.user.get('claimed_achievements', []))

        # 1. first_sign
        if 'first_sign' not in claimed and self.user['stats'].get('stages_completed', 0) >= 1:
            new_unlocked.append('first_sign')

        # 2. streak_3
        if 'streak_3' not in claimed and self.user['streak'] >= 3:
            new_unlocked.append('streak_3')

        # 3. diligent_student (5 stage)
        if 'diligent_student' not in claimed and self.user['stats'].get('stages_completed', 0) >= 5:
            new_unlocked.append('diligent_student')

        # 4. perfect_lesson
        if 'perfect_lesson' not in claimed and self.user['stats'].get('perfect_lessons', 0) >= 1:
            new_unlocked.append('perfect_lesson')

        # 5. camera_master
        if 'camera_master' not in claimed and self.user['stats'].get('camera_tests_passed', 0) >= 3:
            new_unlocked.append('camera_master')

        # 6. coin_hunter
        if 'coin_hunter' not in claimed and self.user['coins'] >= 75:
            new_unlocked.append('coin_hunter')

        # 7. rich_learner
        if 'rich_learner' not in claimed and self.user['coins'] >= 200:
            new_unlocked.append('rich_learner')

        # 8. shopaholic
        if 'shopaholic' not in claimed and self.user['stats'].get('items_bought', 0) >= 1:
            new_unlocked.append('shopaholic')

        # 9. level_1_master (stage 1.10 selesai)
        if 'level_1_master' not in claimed and '1.10' in self.user.get('completed_stages', []):
            new_unlocked.append('level_1_master')

        # 10. grand_master (stage 10.10 selesai)
        if 'grand_master' not in claimed and '10.10' in self.user.get('completed_stages', []):
            new_unlocked.append('grand_master')

        return new_unlocked

    def claim_achievement(self, ach_key):
        ach = ACHIEVEMENTS.get(ach_key)
        if not ach:
            return 0
        claimed = self.user.get('claimed_achievements', [])
        if ach_key not in claimed:
            claimed.append(ach_key)
            self.user['claimed_achievements'] = claimed
            self.user['coins'] += ach['reward_coins']
            self.save_user()
            return ach['reward_coins']
        return 0