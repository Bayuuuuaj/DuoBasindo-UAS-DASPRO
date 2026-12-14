"""
=============================================================================
  DUOBISINDO - PLATFORM BELAJAR BAHASA ISYARAT INDONESIA GAMIFIKASI
  (Pure Python Desktop Application - 100% Standard Library Python)
  Kurikulum Master: 10 Level x 10 Stage + Simulator Rekonstruksi Isyarat
  Bebas dari Library AI/Computer Vision - Khusus UAS Pemrograman Dasar (DASPRO)
=============================================================================
"""

import os
import sys
import time
import math
import random
import datetime
import threading
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, font as tkfont

try:
    import winsound
    HAS_SOUND = True
except ImportError:
    HAS_SOUND = False

import duo_data
from duo_data import ALL_LETTERS, POSE_RULES, VOCAB_DATA, LEVELS, STAGES, SHOP_ITEMS, ACHIEVEMENTS

# Palet Warna Resmi Duolingo (DuoBasindo Edition)
BG_DARK       = "#131F24"
BG_CARD       = "#1A2F36"
BG_CARD_LIGHT = "#233540"
BORDER_COL    = "#2B4A58"
ACCENT_GREEN      = "#58CC02"
ACCENT_GREEN_DARK = "#46A302"
ACCENT_GOLD   = "#FFC800"
ACCENT_FLAME  = "#FF9600"
ACCENT_BLUE   = "#1CB0F6"
ACCENT_PURPLE = "#CE82FF"
ACCENT_RED    = "#FF4B4B"
TEXT_MAIN     = "#FFFFFF"
TEXT_MUTED    = "#7F9EA9"

def play_sound(sound_type="correct"):
    if not HAS_SOUND:
        return
    def _run():
        try:
            if sound_type == "correct":
                winsound.Beep(1046, 90)  # C6
                winsound.Beep(1318, 140) # E6
            elif sound_type == "victory":
                winsound.Beep(523, 80)
                winsound.Beep(659, 80)
                winsound.Beep(784, 110)
                winsound.Beep(1046, 220)
            elif sound_type == "buy":
                winsound.Beep(880, 130)
            elif sound_type == "wrong":
                winsound.Beep(330, 200)
        except Exception:
            pass
    threading.Thread(target=_run, daemon=True).start()

# ENGINE GRAFIS VEKTOR 2D: SIMULATOR ISYARAT TANGAN (TKINTER CANVAS)
class HandCanvasRenderer:
    """Menggambar anatomi tangan geometris 2D murni menggunakan Tkinter Canvas."""
    @staticmethod
    def draw_single_hand(cv, cx, cy, is_left, index_state, thumb_state, others_state, col_wrist="#2B4A58", col_joint="#1CB0F6", col_bone="#7F9EA9"):
        dx = -1 if is_left else 1

        # Pergelangan Tangan (Wrist)
        cv.create_rectangle(cx - 30, cy + 85, cx + 30, cy + 130, fill=BG_CARD, outline=col_wrist, width=2)
        cv.create_text(cx, cy + 108, text="Tangan Kiri" if is_left else "Tangan Kanan", fill=TEXT_MUTED, font=("Helvetica", 8, "bold"))

        # Telapak Tangan (Palm)
        palm_pts = [cx - 36, cy + 85, cx + 36, cy + 85, cx + 42, cy + 20, cx - 42, cy + 20]
        cv.create_polygon(palm_pts, fill=BG_CARD, outline=col_wrist, width=2)

        # 1. IBU JARI (THUMB)
        t_base_x = cx + (38 * dx)
        t_base_y = cy + 60
        if thumb_state == 'terbuka':
            t_mid_x = t_base_x + (30 * dx)
            t_mid_y = t_base_y - 20
            t_tip_x = t_mid_x + (25 * dx)
            t_tip_y = t_mid_y - 30
        elif thumb_state == 'melengkung':
            t_mid_x = t_base_x + (20 * dx)
            t_mid_y = t_base_y - 25
            t_tip_x = cx + (15 * dx)
            t_tip_y = t_mid_y - 20
        else: # tekuk
            t_mid_x = cx + (10 * dx)
            t_mid_y = t_base_y - 15
            t_tip_x = cx + (5 * dx)
            t_tip_y = t_base_y - 30

        cv.create_line(t_base_x, t_base_y, t_mid_x, t_mid_y, t_tip_x, t_tip_y, fill=col_bone, width=6, capstyle="round", joinstyle="round")
        cv.create_oval(t_tip_x-5, t_tip_y-5, t_tip_x+5, t_tip_y+5, fill=col_joint, outline="#FFFFFF")

        # 2. JARI TELUNJUK (INDEX FINGER)
        i_base_x = cx + (20 * dx)
        i_base_y = cy + 20
        if index_state == 'lurus':
            i_mid_x = i_base_x + (5 * dx)
            i_mid_y = i_base_y - 45
            i_tip_x = i_mid_x
            i_tip_y = i_mid_y - 45
        elif index_state == 'melengkung':
            i_mid_x = i_base_x + (18 * dx)
            i_mid_y = i_base_y - 35
            i_tip_x = i_base_x - (5 * dx)
            i_tip_y = i_mid_y - 25
        elif index_state == 'mendatar':
            i_mid_x = i_base_x - (35 * dx)
            i_mid_y = i_base_y - 15
            i_tip_x = i_mid_x - (35 * dx)
            i_tip_y = i_mid_y
        else: # tekuk
            i_mid_x = i_base_x + (4 * dx)
            i_mid_y = i_base_y - 18
            i_tip_x = i_base_x
            i_tip_y = i_base_y + 10

        cv.create_line(i_base_x, i_base_y, i_mid_x, i_mid_y, i_tip_x, i_tip_y, fill=col_bone, width=6, capstyle="round", joinstyle="round")
        cv.create_oval(i_tip_x-5, i_tip_y-5, i_tip_x+5, i_tip_y+5, fill=col_joint, outline="#FFFFFF")

        # 3. JARI TENGAH (MIDDLE FINGER)
        m_base_x = cx + (2 * dx)
        m_base_y = cy + 20
        if others_state == 'lurus':
            m_mid_x = m_base_x
            m_mid_y = m_base_y - 50
            m_tip_x = m_mid_x
            m_tip_y = m_mid_y - 48
        elif others_state == 'melengkung':
            m_mid_x = m_base_x + (12 * dx)
            m_mid_y = m_base_y - 32
            m_tip_x = m_base_x - (6 * dx)
            m_tip_y = m_mid_y - 25
        else: # tekuk
            m_mid_x = m_base_x
            m_mid_y = m_base_y - 18
            m_tip_x = m_base_x
            m_tip_y = m_base_y + 12

        cv.create_line(m_base_x, m_base_y, m_mid_x, m_mid_y, m_tip_x, m_tip_y, fill=col_bone, width=6, capstyle="round", joinstyle="round")
        cv.create_oval(m_tip_x-5, m_tip_y-5, m_tip_x+5, m_tip_y+5, fill=col_joint, outline="#FFFFFF")

        # 4. JARI MANIS (RING FINGER)
        r_base_x = cx - (16 * dx)
        r_base_y = cy + 22
        if others_state == 'lurus':
            r_mid_x = r_base_x - (2 * dx)
            r_mid_y = r_base_y - 45
            r_tip_x = r_mid_x
            r_tip_y = r_mid_y - 40
        elif others_state == 'melengkung':
            r_mid_x = r_base_x + (10 * dx)
            r_mid_y = r_base_y - 30
            r_tip_x = r_base_x - (5 * dx)
            r_tip_y = r_mid_y - 22
        else: # tekuk
            r_mid_x = r_base_x
            r_mid_y = r_base_y - 16
            r_tip_x = r_base_x
            r_tip_y = r_base_y + 12

        cv.create_line(r_base_x, r_base_y, r_mid_x, r_mid_y, r_tip_x, r_tip_y, fill=col_bone, width=5, capstyle="round", joinstyle="round")
        cv.create_oval(r_tip_x-4, r_tip_y-4, r_tip_x+4, r_tip_y+4, fill=col_joint, outline="#FFFFFF")

        # 5. KELINGKING (PINKY)
        p_base_x = cx - (30 * dx)
        p_base_y = cy + 28
        if others_state == 'lurus':
            p_mid_x = p_base_x - (6 * dx)
            p_mid_y = p_base_y - 36
            p_tip_x = p_mid_x
            p_tip_y = p_mid_y - 32
        elif others_state == 'melengkung':
            p_mid_x = p_base_x + (8 * dx)
            p_mid_y = p_base_y - 24
            p_tip_x = p_base_x - (4 * dx)
            p_tip_y = p_mid_y - 18
        else: # tekuk
            p_mid_x = p_base_x
            p_mid_y = p_base_y - 14
            p_tip_x = p_base_x
            p_tip_y = p_base_y + 12

        cv.create_line(p_base_x, p_base_y, p_mid_x, p_mid_y, p_tip_x, p_tip_y, fill=col_bone, width=5, capstyle="round", joinstyle="round")
        cv.create_oval(p_tip_x-4, p_tip_y-4, p_tip_x+4, p_tip_y+4, fill=col_joint, outline="#FFFFFF")

        return {'thumb_tip': (t_tip_x, t_tip_y), 'index_tip': (i_tip_x, i_tip_y)}

    @classmethod
    def render(cls, cv, w, h, hands_count, index_pos, thumb_pos, others_pos, contact_pos, is_success=False):
        cv.delete("all")
        cv.create_rectangle(0, 0, w, h, fill="#0F172A", outline="")

        col_joint = ACCENT_GREEN if is_success else ACCENT_BLUE
        col_bone = "#E2E8F0" if is_success else "#94A3B8"

        cy = h // 2

        if hands_count == 1:
            # Hanya 1 tangan (tangan kanan)
            cx = w // 2
            cls.draw_single_hand(cv, cx, cy, is_left=False, index_state=index_pos, thumb_state=thumb_pos, others_state=others_pos, col_joint=col_joint, col_bone=col_bone)
        else:
            # 2 tangan (tangan kiri & tangan kanan)
            cx_l = (w // 2) - 120
            cx_r = (w // 2) + 120

            tips_l = cls.draw_single_hand(cv, cx_l, cy, is_left=True, index_state=index_pos, thumb_state=thumb_pos, others_state=others_pos, col_joint=col_joint, col_bone=col_bone)
            tips_r = cls.draw_single_hand(cv, cx_r, cy, is_left=False, index_state=index_pos, thumb_state=thumb_pos, others_state=others_pos, col_joint=col_joint, col_bone=col_bone)

            # Gambar Interaksi Titik Kontak (Contact Points)
            if contact_pos == 'ujung_bertemu':
                # Garis penghubung ujung telunjuk membentuk segitiga /\\
                cv.create_line(tips_l['index_tip'][0], tips_l['index_tip'][1], w // 2, cy - 75, tips_r['index_tip'][0], tips_r['index_tip'][1], fill=ACCENT_GREEN, width=3, dash=(4, 2))
                cv.create_oval((w//2)-10, cy-85, (w//2)+10, cy-65, outline=ACCENT_GREEN, width=2)
                cv.create_text(w // 2, cy - 95, text="Ujung Bertemu /\\", fill=ACCENT_GREEN, font=("Helvetica", 9, "bold"))

            elif contact_pos == 'menempel':
                # Kontak sisi samping
                cv.create_line(cx_l + 25, cy + 20, cx_r - 25, cy + 20, fill=ACCENT_BLUE, width=3, dash=(3, 3))
                cv.create_text(w // 2, cy + 35, text="Sisi Menempel ||", fill=ACCENT_BLUE, font=("Helvetica", 9, "bold"))

            elif contact_pos == 'menyilang':
                # Menyilang tengah
                cv.create_line((w//2)-25, cy-25, (w//2)+25, cy+25, fill=ACCENT_GOLD, width=3)
                cv.create_line((w//2)-25, cy+25, (w//2)+25, cy-25, fill=ACCENT_GOLD, width=3)
                cv.create_text(w // 2, cy + 45, text="Saling Menyilang ✕", fill=ACCENT_GOLD, font=("Helvetica", 9, "bold"))

        # Watermark Simulator
        status_txt = "✅ Konfigurasi Tervalidasi Sesuai Kaidah BISINDO" if is_success else "⚙️ Sesuaikan Kontrol di Samping untuk Mencocokkan Isyarat"
        status_col = ACCENT_GREEN if is_success else TEXT_MUTED
        cv.create_text(w // 2, h - 20, text=status_txt, fill=status_col, font=("Helvetica", 9, "italic"))


class VideoGifPlayer(tk.Frame):
    """Pemutar animasi video peragaan BISINDO (.gif) menggunakan Pure Python Tkinter."""
    def __init__(self, master, bg="#0F172A", show_controls=True, **kwargs):
        super().__init__(master, bg=bg, **kwargs)
        self._bg = bg
        self._frames = []
        self._idx = 0
        self._playing = True
        self._slow = False
        self._after_id = None
        self._current_key = None

        if show_controls:
            bar = tk.Frame(self, bg=BG_CARD_LIGHT, padx=8, pady=5)
            bar.pack(fill="x", side="bottom")
            self.btn_play = tk.Button(
                bar, text="⏸ Jeda", font=("Segoe UI", 8, "bold"),
                fg=TEXT_MAIN, bg=BG_CARD, bd=0, padx=10, pady=3, cursor="hand2",
                command=self.toggle_play
            )
            self.btn_play.pack(side="left")

            self.btn_speed = tk.Button(
                bar, text="🐢 0.5x Lambat", font=("Segoe UI", 8, "bold"),
                fg=ACCENT_BLUE, bg=BG_CARD, bd=0, padx=10, pady=3, cursor="hand2",
                command=self.toggle_speed
            )
            self.btn_speed.pack(side="left", padx=6)

            self.lbl_badge = tk.Label(
                bar, text="🎥 Video Peragaan Asli", font=("Segoe UI", 8, "bold"),
                fg=ACCENT_GREEN, bg=BG_CARD_LIGHT
            )
            self.lbl_badge.pack(side="right")

        self.lbl_video = tk.Label(self, bg=bg, fg=TEXT_MUTED, font=("Segoe UI", 10))
        self.lbl_video.pack(fill="both", expand=True, padx=6, pady=6)

        self.bind("<Destroy>", self._on_destroy)

    def _on_destroy(self, _event=None):
        self.stop()
        self._frames = []

    def stop(self):
        if self._after_id:
            try:
                self.after_cancel(self._after_id)
            except Exception:
                pass
            self._after_id = None

    def load_video(self, key, fallback_text="Video peragaan belum tersedia untuk item ini."):
        self.stop()
        self._frames = []
        self._idx = 0
        self._playing = True
        self._current_key = key

        if hasattr(self, 'btn_play') and self.btn_play.winfo_exists():
            self.btn_play.configure(text="⏸ Jeda")

        path = duo_data.get_video_path(key)
        if not path:
            self.lbl_video.configure(image="", text=fallback_text)
            if hasattr(self, 'lbl_badge') and self.lbl_badge.winfo_exists():
                self.lbl_badge.configure(text="Panduan Teks", fg=TEXT_MUTED)
            return False

        frames = []
        idx = 0
        while True:
            try:
                frame = tk.PhotoImage(file=path, format=f"gif -index {idx}")
                frames.append(frame)
                idx += 1
            except tk.TclError:
                break

        if not frames:
            self.lbl_video.configure(image="", text=fallback_text)
            return False

        self._frames = frames
        self.lbl_video.configure(text="", image=self._frames[0])
        if hasattr(self, 'lbl_badge') and self.lbl_badge.winfo_exists():
            self.lbl_badge.configure(text=f"🎥 Video Asli ({len(frames)} frame)", fg=ACCENT_GREEN)
        self._schedule_next()
        return True

    def _schedule_next(self):
        if not self._playing or len(self._frames) <= 1:
            return
        if not self.winfo_exists() or not self.lbl_video.winfo_exists():
            return
        delay = 220 if self._slow else 110
        self._after_id = self.after(delay, self._next_frame)

    def _next_frame(self):
        self._after_id = None
        if not self._playing or not self._frames:
            return
        if not self.winfo_exists() or not self.lbl_video.winfo_exists():
            return
        self._idx = (self._idx + 1) % len(self._frames)
        self.lbl_video.configure(image=self._frames[self._idx])
        self._schedule_next()

    def toggle_play(self):
        if not self._frames:
            return
        self._playing = not self._playing
        if hasattr(self, 'btn_play') and self.btn_play.winfo_exists():
            self.btn_play.configure(text="⏸ Jeda" if self._playing else "▶ Putar")
        if self._playing:
            self._schedule_next()
        else:
            self.stop()

    def toggle_speed(self):
        self._slow = not self._slow
        if hasattr(self, 'btn_speed') and self.btn_speed.winfo_exists():
            if self._slow:
                self.btn_speed.configure(text="⚡ 1x Normal", fg=ACCENT_GOLD)
            else:
                self.btn_speed.configure(text="🐢 0.5x Lambat", fg=ACCENT_BLUE)


class DuoBisindoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DuoBasindo - Platform Pembelajaran BISINDO Gamifikasi (Pure Python)")
        self.root.geometry("1220x800")
        self.root.minsize(1050, 720)
        self.root.configure(bg=BG_DARK)

        # Style Duolingo untuk ttk Progressbar
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure(
            "Duo.Horizontal.TProgressbar",
            troughcolor="#0E171B",
            background=ACCENT_GREEN,
            bordercolor=BORDER_COL,
            lightcolor=ACCENT_GREEN,
            darkcolor=ACCENT_GREEN_DARK,
            thickness=12
        )

        # Inisialisasi Data Manager
        self.data_mgr = duo_data.DuoDataManager()

        # State Stage & Simulator
        self.active_stage = None
        self.active_level = None
        self.target_letters = []
        self.current_target_idx = 0
        self.time_left = 35
        self.timer_id = None
        self.hint_revealed = False
        self.sim_reset_hint_per_letter = False

        # State Kontrol Simulator
        self.sim_hands_var = tk.IntVar(value=1)
        self.sim_index_var = tk.StringVar(value="lurus")
        self.sim_thumb_var = tk.StringVar(value="terbuka")
        self.sim_others_var = tk.StringVar(value="tekuk")
        self.sim_contact_var = tk.StringVar(value="tidak_ada")

        # State Latihan Terbimbing (Guided Practice)
        self.practice_queue = []
        self.practice_total = 0
        self.practice_correct = 0
        self.practice_mistakes = 0

        # State Flashcard
        self.fc_idx = 0
        self.fc_flipped = False
        self.fc_mode = 'letters'
        self.fc_pool_len = 0

        self.current_screen_name = "levels"
        self._active_scroll_canvas = None
        self.root.bind("<MouseWheel>", self._on_mousewheel)

        # Build UI
        self.build_header()
        self.build_main_layout()

        # Buka screen pertama: Level Map
        self.show_screen("levels")

    # HEADER BAR (Streak, Koin, XP, Nyawa & Profil Login)
    def build_header(self):
        self.header = tk.Frame(
            self.root, bg=BG_CARD, height=64,
            highlightthickness=2, highlightbackground=ACCENT_GREEN
        )
        self.header.pack(fill="x", side="top")
        self.header.pack_propagate(False)

        # Logo & App Title (Kiri)
        f_logo = tk.Frame(self.header, bg=BG_CARD)
        f_logo.pack(side="left", padx=(12, 8))

        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "logo_bisindo_transparent.png")
        if os.path.exists(logo_path):
            try:
                raw = tk.PhotoImage(file=logo_path)
                self._logo_img = raw.subsample(9, 9)
                self._window_icon = raw.subsample(7, 7)
                self.root.iconphoto(True, self._window_icon)
                tk.Label(f_logo, image=self._logo_img, bg=BG_CARD).pack(side="left", padx=(0, 8))
            except Exception:
                pass

        title_col = tk.Frame(f_logo, bg=BG_CARD)
        title_col.pack(side="left")
        logo_txt_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "logo_text_transparent.png")
        if os.path.exists(logo_txt_path):
            try:
                raw_txt = tk.PhotoImage(file=logo_txt_path)
                self._logo_text_img = raw_txt.subsample(2, 2)
                tk.Label(title_col, image=self._logo_text_img, bg=BG_CARD).pack(anchor="w", pady=(2, 0))
            except Exception:
                tk.Label(title_col, text="Duobisindo", font=("Segoe UI", 14, "bold"), fg=ACCENT_GREEN, bg=BG_CARD).pack(anchor="w")
        else:
            tk.Label(title_col, text="Duobisindo", font=("Segoe UI", 14, "bold"), fg=ACCENT_GREEN, bg=BG_CARD).pack(anchor="w")
        tk.Label(title_col, text="Kelompok 10 Jaya brok", font=("Segoe UI", 7, "bold"), fg=ACCENT_BLUE, bg=BG_CARD).pack(anchor="w")

        # Status Bar Stats (Kanan - dipack lebih dulu agar tidak terpotong di kanan)
        self.stats_frame = tk.Frame(self.header, bg=BG_CARD)
        self.stats_frame.pack(side="right", padx=(4, 10))

        # Tombol Profil / Login Aktif di Header (Tengah-Kiri)
        self.profile_btn_frame = tk.Frame(self.header, bg=BG_CARD_LIGHT, padx=7, pady=3, highlightthickness=1, highlightbackground=ACCENT_GREEN, cursor="hand2")
        self.profile_btn_frame.pack(side="left", padx=6)
        self.profile_btn_frame.bind("<Button-1>", lambda e: self.show_login_dialog())

        self.lbl_profile_avatar = tk.Label(self.profile_btn_frame, text=self.data_mgr.user.get('avatar', '🧑‍💻'), font=("Segoe UI Emoji", 10), fg=TEXT_MAIN, bg=BG_CARD_LIGHT)
        self.lbl_profile_avatar.pack(side="left")
        self.lbl_profile_avatar.bind("<Button-1>", lambda e: self.show_login_dialog())

        self.lbl_profile_name = tk.Label(self.profile_btn_frame, text=f" {self.data_mgr.user.get('username', 'User')} ", font=("Segoe UI", 9, "bold"), fg=TEXT_MAIN, bg=BG_CARD_LIGHT)
        self.lbl_profile_name.pack(side="left")
        self.lbl_profile_name.bind("<Button-1>", lambda e: self.show_login_dialog())

        btn_switch = tk.Button(self.profile_btn_frame, text="Ganti", font=("Segoe UI", 8, "bold"), fg=ACCENT_GREEN, bg=BG_CARD_LIGHT, bd=0, padx=4, pady=1, cursor="hand2", command=self.show_login_dialog)
        btn_switch.pack(side="left", padx=(3, 0))

        self.refresh_header_stats()

    def refresh_header_stats(self):
        u = self.data_mgr.user
        if hasattr(self, 'lbl_profile_avatar') and self.lbl_profile_avatar.winfo_exists():
            self.lbl_profile_avatar.configure(text=u.get('avatar', '🧑‍💻'))
        if hasattr(self, 'lbl_profile_name') and self.lbl_profile_name.winfo_exists():
            self.lbl_profile_name.configure(text=f" {u.get('username', 'User')} ")
        if hasattr(self, 'lbl_sb_avatar') and self.lbl_sb_avatar.winfo_exists():
            self.lbl_sb_avatar.configure(text=u.get('avatar', '🧑‍💻'))
        if hasattr(self, 'lbl_sb_name') and self.lbl_sb_name.winfo_exists():
            self.lbl_sb_name.configure(text=u.get('username', 'User'))

        for w in self.stats_frame.winfo_children():
            w.destroy()

        # Streak
        f_streak = tk.Frame(self.stats_frame, bg="#1E1200", padx=7, pady=3, highlightthickness=1, highlightbackground=ACCENT_FLAME)
        f_streak.pack(side="left", padx=2)
        tk.Label(f_streak, text=f"🔥 {u.get('streak', 1)} Hari", font=("Segoe UI", 9, "bold"), fg=ACCENT_FLAME, bg="#1E1200").pack()

        # Koin
        f_coins = tk.Frame(self.stats_frame, bg="#1E1700", padx=7, pady=3, highlightthickness=1, highlightbackground=ACCENT_GOLD)
        f_coins.pack(side="left", padx=2)
        tk.Label(f_coins, text=f"🪙 {u.get('coins', 0)}", font=("Segoe UI", 9, "bold"), fg=ACCENT_GOLD, bg="#1E1700").pack()

        # XP
        f_xp = tk.Frame(self.stats_frame, bg="#001A26", padx=7, pady=3, highlightthickness=1, highlightbackground=ACCENT_BLUE)
        f_xp.pack(side="left", padx=2)
        tk.Label(f_xp, text=f"⚡ {u.get('xp', 0)} XP", font=("Segoe UI", 9, "bold"), fg=ACCENT_BLUE, bg="#001A26").pack()

        # Nyawa / Lives (dapat diklik untuk pulihkan / pakai Extra Life)
        f_lives = tk.Frame(self.stats_frame, bg="#200A0A", padx=7, pady=3, highlightthickness=1, highlightbackground=ACCENT_RED, cursor="hand2")
        f_lives.pack(side="left", padx=2)
        lbl_lives = tk.Label(f_lives, text=f"💖 {u.get('lives', 5)}", font=("Segoe UI", 9, "bold"), fg=ACCENT_RED, bg="#200A0A", cursor="hand2")
        lbl_lives.pack()
        f_lives.bind("<Button-1>", lambda e: self.handle_lives_click())
        lbl_lives.bind("<Button-1>", lambda e: self.handle_lives_click())

        # Mini XP progress bar di sidebar
        if hasattr(self, 'sb_xp_canvas') and self.sb_xp_canvas.winfo_exists():
            xp_val = u.get('xp', 0)
            xp_in_tier = xp_val % 200
            tier_num = (xp_val // 200) + 1
            if hasattr(self, 'lbl_sb_xp') and self.lbl_sb_xp.winfo_exists():
                self.lbl_sb_xp.configure(text=f"Tier {tier_num}  •  {xp_in_tier}/200 XP")
            self.sb_xp_canvas.delete("all")
            self.sb_xp_canvas.create_rectangle(0, 0, 190, 6, fill="#0E171B", outline="")
            fill_w = max(4, int((xp_in_tier / 200.0) * 190)) if xp_in_tier > 0 else 0
            if fill_w > 0:
                self.sb_xp_canvas.create_rectangle(0, 0, fill_w, 6, fill=ACCENT_GREEN, outline="")

    # MAIN LAYOUT (Sidebar + Content View)
    def build_main_layout(self):
        container = tk.Frame(self.root, bg=BG_DARK)
        container.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = tk.Frame(container, bg=BG_CARD, width=230, highlightthickness=1, highlightbackground=BORDER_COL)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        menu_items = [
            ("🗺️  Peta Level", "levels"),
            ("🎥  Video Isyarat", "sandbox"),
            ("🃏  Flashcards", "flashcards"),
            ("🏪  Toko Power", "shop"),
            ("🏆  Peringkat", "leaderboard"),
            ("🎖️  Pencapaian", "achievements"),
        ]

        self.nav_buttons = {}
        self.nav_stripes = {}
        tk.Label(self.sidebar, text="BELAJAR ISYARAT", font=("Segoe UI", 8, "bold"), fg=ACCENT_GREEN, bg=BG_CARD).pack(anchor="w", padx=20, pady=(14, 6))

        for text, key in menu_items:
            row = tk.Frame(self.sidebar, bg=BG_CARD)
            row.pack(fill="x", padx=10, pady=2)

            stripe = tk.Frame(row, bg=BG_CARD, width=4)
            stripe.pack(side="left", fill="y")

            btn = tk.Button(
                row,
                text=f"  {text}",
                font=("Segoe UI", 10, "bold"),
                fg=TEXT_MAIN,
                bg=BG_CARD,
                activebackground=BG_CARD_LIGHT,
                activeforeground=ACCENT_GREEN,
                bd=0,
                anchor="w",
                padx=10,
                pady=7,
                cursor="hand2",
                command=lambda k=key: self.show_screen(k)
            )
            btn.pack(side="left", fill="x", expand=True)
            self.nav_buttons[key] = btn
            self.nav_stripes[key] = stripe

        # Profile footer sidebar + XP mini progress bar
        self.sidebar_profile = tk.Frame(self.sidebar, bg=BG_CARD_LIGHT, padx=10, pady=8, highlightthickness=1, highlightbackground=BORDER_COL)
        self.sidebar_profile.pack(side="bottom", fill="x", padx=10, pady=(0, 8))

        sp_top = tk.Frame(self.sidebar_profile, bg=BG_CARD_LIGHT)
        sp_top.pack(fill="x")
        self.lbl_sb_avatar = tk.Label(sp_top, text=self.data_mgr.user.get('avatar', '🧑‍💻'), font=("Segoe UI Emoji", 11), fg=TEXT_MAIN, bg=BG_CARD_LIGHT)
        self.lbl_sb_avatar.pack(side="left")
        self.lbl_sb_name = tk.Label(sp_top, text=self.data_mgr.user.get('username', 'Siswa'), font=("Segoe UI", 9, "bold"), fg=TEXT_MAIN, bg=BG_CARD_LIGHT, anchor="w")
        self.lbl_sb_name.pack(side="left", padx=5)

        xp_val = self.data_mgr.user.get('xp', 0)
        self.lbl_sb_xp = tk.Label(self.sidebar_profile, text=f"Tier {(xp_val // 200) + 1}  •  {xp_val % 200}/200 XP", font=("Segoe UI", 8, "bold"), fg=ACCENT_BLUE, bg=BG_CARD_LIGHT, anchor="w")
        self.lbl_sb_xp.pack(fill="x", pady=(4, 2))

        self.sb_xp_canvas = tk.Canvas(self.sidebar_profile, width=190, height=6, bg="#0E171B", highlightthickness=0)
        self.sb_xp_canvas.pack(anchor="w", pady=(0, 5))
        self.refresh_header_stats()

        btn_sb_login = tk.Button(self.sidebar_profile, text="🔑 Ganti / Tambah Siswa", font=("Segoe UI", 8, "bold"), fg=ACCENT_GREEN, bg=BG_DARK, bd=0, pady=4, cursor="hand2", command=self.show_login_dialog)
        btn_sb_login.pack(fill="x", pady=(2, 0))

        # Info footer sidebar
        f_info = tk.Frame(self.sidebar, bg=BG_CARD)
        f_info.pack(side="bottom", fill="x", padx=12, pady=(4, 4))
        tk.Label(f_info, text="UPI Kampus Cibiru", font=("Segoe UI", 8, "bold"), fg=TEXT_MUTED, bg=BG_CARD).pack()
        tk.Label(f_info, text="Pure Python Standard Library", font=("Segoe UI", 8), fg=ACCENT_GREEN, bg=BG_CARD).pack()

        # Content Area
        self.content_area = tk.Frame(container, bg=BG_DARK)
        self.content_area.pack(side="right", fill="both", expand=True)

    def _clear_content(self):
        self._active_scroll_canvas = None
        for w in self.content_area.winfo_children():
            w.destroy()

    def show_screen(self, screen_name):
        self.stop_timer()
        self.current_screen_name = screen_name

        # Update style tombol aktif dengan indikator garis hijau kiri
        for key, btn in self.nav_buttons.items():
            stripe = self.nav_stripes.get(key)
            if key == screen_name:
                btn.configure(bg=BG_CARD_LIGHT, fg=ACCENT_GREEN)
                if stripe:
                    stripe.configure(bg=ACCENT_GREEN)
            else:
                btn.configure(bg=BG_CARD, fg=TEXT_MAIN)
                if stripe:
                    stripe.configure(bg=BG_CARD)

        self._clear_content()

        if screen_name == "levels":
            self.render_levels_screen()
        elif screen_name == "sandbox":
            self.render_sandbox_screen()
        elif screen_name == "flashcards":
            self.render_flashcards_screen()
        elif screen_name == "shop":
            self.render_shop_screen()
        elif screen_name == "leaderboard":
            self.render_leaderboard_screen()
        elif screen_name == "achievements":
            self.render_achievements_screen()

    @staticmethod
    def _contrast_fg(hex_color):
        """Memastikan teks di atas tombol berwarna tetap kontras >= 4.5:1."""
        c = hex_color.lstrip("#")
        if len(c) != 6:
            return "#FFFFFF"
        r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
        lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
        return "#131F24" if lum > 0.55 else "#FFFFFF"

    def _on_mousewheel(self, event):
        cv = self._active_scroll_canvas
        if not cv or not cv.winfo_exists():
            return
        bbox = cv.bbox("all")
        if bbox and (bbox[3] - bbox[1]) > cv.winfo_height():
            cv.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _bind_scroll_canvas(self, canvas, inner_frame):
        """Menghubungkan ukuran frame ke lebar canvas serta dukungan scroll mousewheel aman."""
        inner_win = canvas.create_window((0, 0), window=inner_frame, anchor="nw")
        inner_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(inner_win, width=max(100, e.width - 10)))
        canvas.bind("<Enter>", lambda e, c=canvas: setattr(self, "_active_scroll_canvas", c))
        canvas.bind("<Leave>", lambda e, c=canvas: setattr(self, "_active_scroll_canvas", None) if self._active_scroll_canvas is c else None)
        return inner_win

    def handle_lives_click(self):
        u = self.data_mgr.user
        lives = int(u.get('lives', 0))
        extra_qty = u.get('inventory', {}).get('extra_life', 0)
        if lives >= 5:
            messagebox.showinfo("Info Nyawa 💖", "Nyawa Anda masih penuh (5/5)!")
            return
        if extra_qty > 0:
            if messagebox.askyesno("Pulihkan Nyawa 💖", f"Nyawa Anda saat ini {lives}/5.\nGunakan 1 item Extra Life dari tas (tersisa {extra_qty}) untuk memulihkan +1 nyawa?"):
                ok, msg = self.data_mgr.use_extra_life()
                if ok:
                    play_sound("buy")
                    self.refresh_header_stats()
                    if self.current_screen_name == "shop":
                        self.show_screen("shop")
                    messagebox.showinfo("Nyawa Pulih 💖", msg)
            return
        if lives == 0 and u.get('coins', 0) < 25:
            if messagebox.askyesno("Bantuan Belajar 💖", "Nyawa Anda 0 dan koin belum cukup untuk membeli Extra Life.\nPulihkan +1 nyawa gratis sekarang agar bisa lanjut belajar?"):
                self.data_mgr.user['lives'] = 1
                self.data_mgr.save_user()
                self.refresh_header_stats()
                play_sound("buy")
            return
        messagebox.showinfo("Pulihkan Nyawa 💖", f"Nyawa Anda saat ini {lives}/5.\nBeli Extra Life di Toko Power-Up (25 Koin) untuk memulihkan nyawa.")

    def _ensure_lives_to_play(self):
        """Memastikan siswa punya minimal 1 nyawa sebelum memulai kuis/simulator."""
        lives = int(self.data_mgr.user.get('lives', 0))
        if lives > 0:
            return True
        extra_qty = self.data_mgr.user.get('inventory', {}).get('extra_life', 0)
        if extra_qty > 0:
            if messagebox.askyesno("Nyawa Habis 💖", f"Nyawa Anda habis (0/5).\nGunakan 1 💖 Extra Life (tersisa {extra_qty}) untuk mulai latihan?"):
                ok, _ = self.data_mgr.use_extra_life()
                if ok:
                    play_sound("buy")
                    self.refresh_header_stats()
                    return True
            return False
        if self.data_mgr.user.get('coins', 0) >= 25:
            if messagebox.askyesno("Nyawa Habis 💖", "Nyawa Anda habis (0/5)! Ingin ke Toko Power-Up untuk membeli Extra Life (25 Koin)?"):
                self.show_screen("shop")
            return False
        if messagebox.askyesno("Nyawa Habis 💖", "Nyawa Anda habis (0/5) dan koin belum cukup.\nPulihkan +1 nyawa gratis sekarang untuk lanjut berlatih?"):
            self.data_mgr.user['lives'] = 1
            self.data_mgr.save_user()
            self.refresh_header_stats()
            play_sound("buy")
            return True
        return False

    def _consume_life_and_check(self):
        """Mengurangi 1 nyawa; mengembalikan True jika masih bisa lanjut, False jika habis."""
        lives = max(0, int(self.data_mgr.user.get('lives', 0)) - 1)
        self.data_mgr.user['lives'] = lives
        self.data_mgr.save_user()
        self.refresh_header_stats()
        if lives > 0:
            return True
        extra_qty = self.data_mgr.user.get('inventory', {}).get('extra_life', 0)
        if extra_qty > 0:
            if messagebox.askyesno("Nyawa Habis 💖", f"Nyawa Anda habis! Gunakan 1 💖 Extra Life (tersisa {extra_qty}) agar bisa melanjutkan sesi ini?"):
                ok, _ = self.data_mgr.use_extra_life()
                if ok:
                    play_sound("buy")
                    self.refresh_header_stats()
                    return True
        messagebox.showerror("Nyawa Habis 💖", "Nyawa Anda habis! Kunjungi Toko Power-Up atau klik ikon 💖 di header untuk memulihkan nyawa.")
        return False

    # 1. SCREEN: PETA 10 LEVEL KURIKULUM MASTER
    def render_levels_screen(self):
        self._clear_content()
        completed_stages = set(self.data_mgr.user.get('completed_stages', []))

        h_frame = tk.Frame(self.content_area, bg=BG_DARK)
        h_frame.pack(fill="x", padx=35, pady=(20, 10))

        if '10.10' in completed_stages:
            tk.Button(
                h_frame,
                text="🏆 Lihat Sertifikat",
                font=("Segoe UI", 10, "bold"),
                fg="#131F24",
                bg=ACCENT_GOLD,
                activebackground="#E6AC00",
                bd=0,
                padx=14,
                pady=7,
                cursor="hand2",
                command=self.show_graduation_certificate
            ).pack(side="right", padx=(10, 0))

        tk.Label(h_frame, text="🗺️ Peta Kurikulum Master BISINDO", font=("Segoe UI", 18, "bold"), fg=TEXT_MAIN, bg=BG_DARK).pack(anchor="w")
        tk.Label(h_frame, text="Pilih level untuk menuntaskan 10 stage pembelajaran dan latihan bertahap", font=("Segoe UI", 10), fg=TEXT_MUTED, bg=BG_DARK).pack(anchor="w")

        # Scrollable list levels
        canvas = tk.Canvas(self.content_area, bg=BG_DARK, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_area, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=BG_DARK)

        self._bind_scroll_canvas(canvas, scrollable_frame)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=(35, 0), pady=10)
        scrollbar.pack(side="right", fill="y", padx=(0, 20), pady=10)

        for idx, lvl in enumerate(LEVELS):
            is_unlocked = (idx == 0 or (lvl['id'] - 1) in self.data_mgr.user.get('completed_levels', []))

            # Hitung stage selesai di level ini
            lvl_stages = [v for k, v in STAGES.items() if v['level_id'] == lvl['id']]
            done_cnt = sum(1 for s in lvl_stages if s['id'] in completed_stages)
            is_lvl_done = (done_cnt >= len(lvl_stages)) if lvl_stages else False

            card_bg = BG_CARD if is_unlocked else "#0E171B"
            card_bd = lvl['color'] if is_unlocked else "#1E2F36"
            stripe_col = lvl['color'] if is_unlocked else "#243942"

            outer_card = tk.Frame(scrollable_frame, bg=card_bg, highlightthickness=2, highlightbackground=card_bd)
            outer_card.pack(fill="x", expand=True, pady=7)

            # Aksen garis vertikal warna level di sisi kiri
            tk.Frame(outer_card, bg=stripe_col, width=6).pack(side="left", fill="y")

            card = tk.Frame(outer_card, bg=card_bg, padx=18, pady=14)
            card.pack(side="left", fill="both", expand=True)

            # Tombol Buka Detail Level (pack kanan lebih dulu agar tidak terpotong)
            right_frame = tk.Frame(card, bg=card_bg)
            right_frame.pack(side="right", padx=10)

            if is_unlocked:
                btn_fg = self._contrast_fg(lvl['color'])
                btn_start = tk.Button(
                    right_frame,
                    text="Buka 10 Stage ➔",
                    font=("Segoe UI", 10, "bold"),
                    fg=btn_fg,
                    bg=lvl['color'],
                    activebackground=BG_CARD_LIGHT,
                    activeforeground=TEXT_MAIN,
                    bd=0,
                    padx=16,
                    pady=8,
                    cursor="hand2",
                    command=lambda l=lvl: self.show_level_detail(l)
                )
                btn_start.pack(anchor="e")
            else:
                tk.Label(right_frame, text="🔒 Selesaikan level sebelumnya", font=("Segoe UI", 9, "italic"), fg=TEXT_MUTED, bg=card_bg).pack(anchor="e")

            # Icon & Header Level
            left_frame = tk.Frame(card, bg=card_bg)
            left_frame.pack(side="left", fill="both", expand=True)

            title_row = tk.Frame(left_frame, bg=card_bg)
            title_row.pack(anchor="w")
            tk.Label(title_row, text=lvl['icon'], font=("Segoe UI Emoji", 16), fg=TEXT_MAIN if is_unlocked else TEXT_MUTED, bg=card_bg).pack(side="left", padx=(0, 10))
            tk.Label(title_row, text=lvl['title'], font=("Segoe UI", 12, "bold"), fg=lvl['color'] if is_unlocked else TEXT_MUTED, bg=card_bg).pack(side="left")

            if is_lvl_done:
                tk.Label(
                    title_row, text=" ✓ Lulus ", font=("Segoe UI", 8, "bold"),
                    fg="#131F24", bg=ACCENT_GREEN, padx=6, pady=2
                ).pack(side="left", padx=10)

            lbl_sub = tk.Label(left_frame, text=lvl['subtitle'], font=("Segoe UI", 9), fg=TEXT_MUTED, bg=card_bg, justify="left")
            lbl_sub.pack(anchor="w", pady=(3, 8))
            left_frame.bind("<Configure>", lambda e, lbl=lbl_sub: lbl.configure(wraplength=max(200, e.width - 15)))

            # Progress bar stage dengan Canvas warna Duolingo
            prog_row = tk.Frame(left_frame, bg=card_bg)
            prog_row.pack(anchor="w", fill="x")
            total_stg = max(1, len(lvl_stages))
            pct = int((done_cnt / total_stg) * 100)

            p_canvas = tk.Canvas(prog_row, width=220, height=10, bg="#0E171B", highlightthickness=0)
            p_canvas.pack(side="left", padx=(0, 10))
            p_canvas.create_rectangle(0, 0, 220, 10, fill="#0E171B", outline="")
            fill_w = int((done_cnt / total_stg) * 220)
            if fill_w > 0:
                p_canvas.create_rectangle(0, 0, fill_w, 10, fill=lvl['color'] if is_unlocked else TEXT_MUTED, outline="")

            tk.Label(prog_row, text=f"{done_cnt}/{len(lvl_stages)} Stage ({pct}%)", font=("Segoe UI", 9, "bold"), fg=TEXT_MUTED, bg=card_bg).pack(side="left")

    # 2. DETAIL LEVEL (Menampilkan 10 Stage per Level)
    def show_level_detail(self, level):
        self.stop_timer()
        self._clear_content()

        lvl_box = tk.Frame(self.content_area, bg=BG_DARK)
        lvl_box.pack(fill="both", expand=True, padx=35, pady=20)

        # Header navigasi
        top_bar = tk.Frame(lvl_box, bg=BG_DARK)
        top_bar.pack(fill="x", pady=(0, 10))

        btn_back = tk.Button(top_bar, text="← Kembali ke Peta Level", font=("Helvetica", 10, "bold"), fg=TEXT_MAIN, bg=BG_CARD, bd=0, padx=14, pady=6, cursor="hand2", command=lambda: self.show_screen("levels"))
        btn_back.pack(side="left")

        tk.Label(top_bar, text=f"{level['icon']} {level['title']}", font=("Helvetica", 15, "bold"), fg=level['color'], bg=BG_DARK).pack(side="left", padx=15)

        # Ringkasan Konsep Level
        desc_box = tk.Frame(lvl_box, bg=BG_CARD, highlightthickness=1, highlightbackground=BORDER_COL, padx=18, pady=10)
        desc_box.pack(fill="x", pady=(0, 12))
        tk.Label(desc_box, text=f"📖 Konsep Pembelajaran {level['title']}:", font=("Helvetica", 10, "bold"), fg=ACCENT_GOLD, bg=BG_CARD).pack(anchor="w")
        tk.Label(desc_box, text=level['desc'], font=("Helvetica", 9), fg=TEXT_MAIN, bg=BG_CARD, wraplength=900, justify="left").pack(anchor="w", pady=(3, 0))

        # Scrollable container untuk 10 stage
        canvas = tk.Canvas(lvl_box, bg=BG_DARK, highlightthickness=0)
        scrollbar = ttk.Scrollbar(lvl_box, orient="vertical", command=canvas.yview)
        scroll_stages = tk.Frame(canvas, bg=BG_DARK)

        self._bind_scroll_canvas(canvas, scroll_stages)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Ambil 10 stage untuk level ini
        level_stages = [v for k, v in STAGES.items() if v['level_id'] == level['id']]
        level_stages.sort(key=lambda x: x['stage_num'])
        completed_stages = set(self.data_mgr.user.get('completed_stages', []))

        for idx, stg in enumerate(level_stages):
            sid = stg['id']
            is_done = sid in completed_stages
            is_unlocked = (idx == 0 or level_stages[idx-1]['id'] in completed_stages or is_done)

            card_bg = BG_CARD if is_unlocked else "#131924"
            card_bd = level['color'] if is_done else (BORDER_COL if is_unlocked else "#242F42")

            s_card = tk.Frame(scroll_stages, bg=card_bg, highlightthickness=1, highlightbackground=card_bd, padx=16, pady=10)
            s_card.pack(fill="x", expand=True, pady=5)

            # Badge Icon Tipe
            icon_str = "🎓" if stg['stage_num'] == 10 else ("🖐️" if 'spell' in stg['type'] or 'simulator' in stg['type'] else "📘")
            tk.Label(s_card, text=icon_str, font=("Segoe UI Emoji", 18), fg=TEXT_MAIN if is_unlocked else TEXT_MUTED, bg=card_bg).pack(side="left", padx=(0, 14))

            # Pack tombol kanan lebih dulu agar tidak terpotong
            right_f = tk.Frame(s_card, bg=card_bg)
            right_f.pack(side="right", padx=5)

            if is_unlocked:
                if stg['type'] == 'spell_own_name':
                    btn_act = tk.Button(right_f, text="Eja Nama Sendiri 🖐️", font=("Segoe UI", 9, "bold"), fg=self._contrast_fg(ACCENT_PURPLE), bg=ACCENT_PURPLE, bd=0, padx=12, pady=6, cursor="hand2", command=lambda s=stg: self.start_spell_own_name(s))
                    btn_act.pack(side="right")
                elif stg['type'] == 'certificate':
                    btn_act = tk.Button(right_f, text="Ujian Ulang 🎓" if is_done else "Ujian Akhir & Sertifikat 🎓", font=("Segoe UI", 9, "bold"), fg="#FFFFFF", bg=ACCENT_RED, bd=0, padx=12, pady=6, cursor="hand2", command=lambda s=stg: self.start_final_exam(s))
                    btn_act.pack(side="right")
                    if is_done:
                        btn_cert = tk.Button(right_f, text="🏆 Lihat Sertifikat", font=("Segoe UI", 9, "bold"), fg="#131F24", bg=ACCENT_GOLD, activebackground="#E6AC00", bd=0, padx=12, pady=6, cursor="hand2", command=self.show_graduation_certificate)
                        btn_cert.pack(side="right", padx=(0, 6))
                elif stg['type'] == 'spell_name':
                    btn_act = tk.Button(right_f, text="Tantangan Isyarat 🖐️", font=("Segoe UI", 9, "bold"), fg=self._contrast_fg(ACCENT_BLUE), bg=ACCENT_BLUE, bd=0, padx=12, pady=6, cursor="hand2", command=lambda s=stg: self.start_simulator_stage(s))
                    btn_act.pack(side="right")
                else:
                    btn_fg = self._contrast_fg(level['color'])
                    btn_quiz = tk.Button(right_f, text="Mulai Belajar 🚀", font=("Segoe UI", 9, "bold"), fg=btn_fg, bg=level['color'], bd=0, padx=14, pady=7, cursor="hand2", command=lambda s=stg: self.start_stage_quiz(s))
                    btn_quiz.pack(side="right", padx=4)

                    if stg.get('camera_targets'):
                        btn_sim = tk.Button(right_f, text="Simulator 🖐️", font=("Segoe UI", 9), fg=TEXT_MAIN, bg=BG_CARD_LIGHT, bd=0, padx=8, pady=6, cursor="hand2", command=lambda s=stg: self.start_simulator_stage(s))
                        btn_sim.pack(side="right", padx=4)
            else:
                tk.Label(right_f, text="Selesaikan stage sebelumnya", font=("Segoe UI", 8, "italic"), fg=TEXT_MUTED, bg=card_bg).pack(side="right")

            info_f = tk.Frame(s_card, bg=card_bg)
            info_f.pack(side="left", fill="both", expand=True)

            status_str = "✅ SELESAI" if is_done else ("⭐ TERSEDIA" if is_unlocked else "🔒 TERKUNCI")
            status_fg = ACCENT_GREEN if is_done else (ACCENT_GOLD if is_unlocked else TEXT_MUTED)
            tk.Label(info_f, text=status_str, font=("Segoe UI", 8, "bold"), fg=status_fg, bg=card_bg).pack(anchor="w")
            tk.Label(info_f, text=stg['title'], font=("Segoe UI", 11, "bold"), fg=TEXT_MAIN if is_unlocked else TEXT_MUTED, bg=card_bg, justify="left").pack(anchor="w")
            lbl_s_sub = tk.Label(info_f, text=stg['subtitle'], font=("Segoe UI", 8), fg=TEXT_MUTED, bg=card_bg, justify="left")
            lbl_s_sub.pack(anchor="w")
            info_f.bind("<Configure>", lambda e, lbl=lbl_s_sub: lbl.configure(wraplength=max(200, e.width - 10)))

    # 3. STAGE LEARNING: TAHAP A (Materi) -> TAHAP B (Kuis Terbimbing)
    def start_stage_quiz(self, stage):
        self.stop_timer()
        if not self._ensure_lives_to_play():
            return
        self.active_stage = stage
        items = stage.get('items', [])
        if stage.get('type') != 'quiz' and items and (items[0] in ALL_LETTERS or items[0] in VOCAB_DATA):
            self.show_stage_material(stage, slide_idx=0)
        else:
            self.start_guided_practice(stage)

    def show_stage_material(self, stage, slide_idx=0):
        items = stage.get('items', [])
        if slide_idx >= len(items):
            self.start_guided_practice(stage)
            return

        key = items[slide_idx]
        is_letter = (key in ALL_LETTERS)
        info = ALL_LETTERS[key] if is_letter else VOCAB_DATA.get(key, {'title': key, 'desc': '-', 'tips': '-', 'cat': '-'})

        self._clear_content()

        mat_box = tk.Frame(self.content_area, bg=BG_DARK)
        mat_box.pack(fill="both", expand=True, padx=40, pady=25)

        # Header Materi
        top_bar = tk.Frame(mat_box, bg=BG_DARK)
        top_bar.pack(fill="x", pady=(0, 15))

        btn_exit = tk.Button(top_bar, text="✕ Tutup", font=("Helvetica", 10, "bold"), fg=TEXT_MUTED, bg=BG_CARD, bd=0, padx=12, pady=5, cursor="hand2", command=lambda: self.show_level_detail(next(l for l in LEVELS if l['id'] == stage['level_id'])))
        btn_exit.pack(side="left")

        tk.Label(top_bar, text=f"📖 MATERI PENGENALAN • Item {slide_idx + 1} dari {len(items)}", font=("Helvetica", 11, "bold"), fg=ACCENT_BLUE, bg=BG_DARK).pack(side="left", padx=15)

        btn_skip = tk.Button(top_bar, text="Langsung Latihan ⏭️", font=("Helvetica", 9, "bold"), fg=ACCENT_BLUE, bg=BG_CARD, bd=0, padx=12, pady=5, cursor="hand2", command=lambda: self.start_guided_practice(stage))
        btn_skip.pack(side="right")

        # Card Pengenalan (Teks Kiri + Video Peragaan Kanan)
        card = tk.Frame(mat_box, bg=BG_CARD, highlightthickness=2, highlightbackground=ACCENT_BLUE, padx=30, pady=22)
        card.pack(fill="both", expand=True)

        # Tombol Aksi Bawah (dipack duluan di bottom agar selalu terlihat)
        bot_bar = tk.Frame(card, bg=BG_CARD)
        bot_bar.pack(side="bottom", fill="x", pady=(16, 0))

        if slide_idx > 0:
            btn_prev_mat = tk.Button(
                bot_bar,
                text="← Sebelumnya",
                font=("Segoe UI", 10, "bold"),
                fg=TEXT_MAIN,
                bg=BG_CARD_LIGHT,
                bd=0,
                padx=18,
                pady=10,
                cursor="hand2",
                command=lambda: self.show_stage_material(stage, slide_idx - 1)
            )
            btn_prev_mat.pack(side="left")

        btn_next = tk.Button(
            bot_bar,
            text="Mengerti, Lanjut ➔" if slide_idx + 1 < len(items) else "Selesai Materi & Mulai Latihan 🚀",
            font=("Segoe UI", 11, "bold"),
            fg="#131F24",
            bg=ACCENT_GREEN,
            activebackground=ACCENT_GREEN_DARK,
            activeforeground="#FFFFFF",
            bd=0,
            padx=26,
            pady=10,
            cursor="hand2",
            command=lambda: self.show_stage_material(stage, slide_idx + 1)
        )
        btn_next.pack(side="right")

        mat_body = tk.Frame(card, bg=BG_CARD)
        mat_body.pack(fill="both", expand=True)

        # Panel Video Peragaan Asli di Kanan
        if duo_data.get_video_path(key):
            vid_panel = tk.Frame(mat_body, bg="#0F172A", highlightthickness=2, highlightbackground=ACCENT_GREEN, width=445)
            vid_panel.pack(side="right", fill="y", padx=(18, 0))
            vid_panel.pack_propagate(False)
            player = VideoGifPlayer(vid_panel, bg="#0F172A")
            player.pack(fill="both", expand=True)
            player.load_video(key)

        info_col = tk.Frame(mat_body, bg=BG_CARD)
        info_col.pack(side="left", fill="both", expand=True)

        badge_txt = f"Kategori: {info.get('category', info.get('cat', 'BISINDO'))}"
        tk.Label(info_col, text=badge_txt, font=("Segoe UI", 10, "bold"), fg=ACCENT_GOLD, bg=BG_CARD_LIGHT, padx=10, pady=4).pack(anchor="w")

        tk.Label(info_col, text=info.get('title', key), font=("Segoe UI", 28, "bold"), fg=TEXT_MAIN, bg=BG_CARD).pack(anchor="w", pady=(12, 5))

        # Deskripsi Bentuk Tangan
        f_desc = tk.Frame(info_col, bg=BG_CARD)
        f_desc.pack(fill="x", pady=8)
        tk.Label(f_desc, text="🖐️ Bentuk Gerakan Tangan:", font=("Segoe UI", 11, "bold"), fg=ACCENT_GREEN, bg=BG_CARD).pack(anchor="w")
        lbl_m_desc = tk.Label(f_desc, text=info.get('desc', '-'), font=("Segoe UI", 11), fg=TEXT_MAIN, bg=BG_CARD, justify="left")
        lbl_m_desc.pack(anchor="w", pady=(4, 0))

        # Tips Posisi & Kontak
        f_tips = tk.Frame(info_col, bg="#0F2733", highlightthickness=1, highlightbackground=ACCENT_BLUE, padx=16, pady=12)
        f_tips.pack(fill="x", pady=12)
        tk.Label(f_tips, text="💡 Tips Kontak & Posisi Jari:", font=("Segoe UI", 10, "bold"), fg=ACCENT_BLUE, bg="#0F2733").pack(anchor="w")
        lbl_m_tips = tk.Label(f_tips, text=info.get('tips', '-'), font=("Segoe UI", 10), fg=TEXT_MAIN, bg="#0F2733", justify="left")
        lbl_m_tips.pack(anchor="w", pady=(3, 0))

        info_col.bind("<Configure>", lambda e: (lbl_m_desc.configure(wraplength=max(240, e.width - 20)), lbl_m_tips.configure(wraplength=max(220, e.width - 40))))

    def start_guided_practice(self, stage):
        self.practice_queue = duo_data.buat_sesi_soal(stage['id'])
        if not self.practice_queue:
            messagebox.showinfo("Latihan", "Materi stage ini siap diujikan di simulator!")
            self.start_simulator_stage(stage)
            return

        self.practice_total = len(self.practice_queue)
        self.practice_correct = 0
        self.practice_mistakes = 0
        self.render_practice_ui()

    def render_practice_ui(self):
        self._clear_content()

        self.prac_frame = tk.Frame(self.content_area, bg=BG_DARK)
        self.prac_frame.pack(fill="both", expand=True, padx=40, pady=25)

        # Header Bar Sesi
        top_bar = tk.Frame(self.prac_frame, bg=BG_DARK)
        top_bar.pack(fill="x", pady=(0, 15))

        btn_exit = tk.Button(top_bar, text="✕ Keluar", font=("Helvetica", 10, "bold"), fg=TEXT_MUTED, bg=BG_CARD, bd=0, padx=12, pady=5, cursor="hand2", command=lambda: self.show_level_detail(next(l for l in LEVELS if l['id'] == self.active_stage['level_id'])))
        btn_exit.pack(side="left")

        # Progress bar Duolingo
        self.prac_pbar = ttk.Progressbar(top_bar, orient="horizontal", length=420, mode="determinate", style="Duo.Horizontal.TProgressbar")
        self.prac_pbar.pack(side="left", padx=20)

        self.lbl_prac_lives = tk.Label(top_bar, text=f"💖 {self.data_mgr.user.get('lives', 5)}", font=("Helvetica", 12, "bold"), fg=ACCENT_RED, bg=BG_DARK)
        self.lbl_prac_lives.pack(side="right")

        # Question Container Card
        self.q_container = tk.Frame(self.prac_frame, bg=BG_CARD, highlightthickness=1, highlightbackground=BORDER_COL, padx=35, pady=25)
        self.q_container.pack(fill="both", expand=True)

        self.feedback_banner = tk.Frame(self.prac_frame, bg=BG_DARK, height=80)
        self.feedback_banner.pack(fill="x", side="bottom", pady=(15, 0))

        self.show_next_question()

    def show_next_question(self):
        for w in self.feedback_banner.winfo_children():
            w.destroy()
        self.feedback_banner.configure(bg=BG_DARK)

        for w in self.q_container.winfo_children():
            w.destroy()

        if not self.practice_queue:
            self.finish_guided_practice()
            return

        current_q = self.practice_queue[0]

        remaining = len(self.practice_queue)
        progress = int(((self.practice_total - remaining) / max(1, self.practice_total)) * 100)
        self.prac_pbar['value'] = progress

        tk.Label(self.q_container, text=current_q.get('prompt', 'Pilihlah jawaban yang benar:'), font=("Segoe UI", 14, "bold"), fg=TEXT_MAIN, bg=BG_CARD, wraplength=760, justify="left").pack(anchor="w", pady=(0, 8))

        q_body = tk.Frame(self.q_container, bg=BG_CARD)
        q_body.pack(fill="both", expand=True)

        # Jika soal tebak visual punya video, tampilkan Video Peragaan di sisi kanan
        vkey = current_q.get('video_key')
        if vkey and duo_data.get_video_path(vkey):
            q_vid_box = tk.Frame(q_body, bg="#0F172A", highlightthickness=2, highlightbackground=ACCENT_BLUE, width=445)
            q_vid_box.pack(side="right", fill="y", padx=(16, 0), pady=4)
            q_vid_box.pack_propagate(False)
            q_player = VideoGifPlayer(q_vid_box, bg="#0F172A")
            q_player.pack(fill="both", expand=True)
            q_player.load_video(vkey)

        q_left = tk.Frame(q_body, bg=BG_CARD)
        q_left.pack(side="left", fill="both", expand=True)

        if current_q.get('clue'):
            clue_box = tk.Frame(q_left, bg="#0F2733", padx=14, pady=8, highlightthickness=1, highlightbackground=ACCENT_BLUE)
            clue_box.pack(fill="x", pady=(0, 12))
            lbl_clue = tk.Label(clue_box, text=current_q['clue'], font=("Segoe UI", 9), fg=TEXT_MAIN, bg="#0F2733", justify="left")
            lbl_clue.pack(anchor="w")
            clue_box.bind("<Configure>", lambda e, lbl=lbl_clue: lbl.configure(wraplength=max(220, e.width - 28)))

        # Choice Buttons (Gen Z Duolingo pill-card style dengan highlight border)
        lvl_obj = next((l for l in LEVELS if l['id'] == self.active_stage['level_id']), None)
        lvl_col = lvl_obj['color'] if lvl_obj else ACCENT_BLUE

        f_choices = tk.Frame(q_left, bg=BG_CARD)
        f_choices.pack(fill="both", expand=True, pady=6)

        self.practice_choice_widgets = {}
        for idx, choice in enumerate(current_q['choices']):
            opt_wrap = tk.Frame(
                f_choices, bg=BG_CARD,
                highlightthickness=2, highlightbackground=BORDER_COL
            )
            opt_wrap.pack(fill="x", pady=6)

            b = tk.Button(
                opt_wrap,
                text=f"  {idx + 1}.   {choice}",
                font=("Helvetica", 11, "bold"),
                fg=TEXT_MAIN,
                bg=BG_CARD,
                activebackground=BG_CARD_LIGHT,
                activeforeground=TEXT_MAIN,
                bd=0,
                padx=18,
                pady=13,
                anchor="w",
                cursor="hand2",
                command=lambda c=choice, q=current_q: self.check_practice_answer(c, q)
            )
            b.pack(fill="x")
            b.bind("<Enter>", lambda e, w=opt_wrap, btn=b, col=lvl_col: (w.configure(highlightbackground=col), btn.configure(bg=BG_CARD_LIGHT)))
            b.bind("<Leave>", lambda e, w=opt_wrap, btn=b: (w.configure(highlightbackground=BORDER_COL), btn.configure(bg=BG_CARD)))
            self.practice_choice_widgets[choice] = (opt_wrap, b)

    def check_practice_answer(self, user_ans, current_q):
        for w in self.feedback_banner.winfo_children():
            w.destroy()

        is_correct = (user_ans == current_q['target'])

        # Highlight pilihan yang diklik dan kunci tombol pilihan
        for choice_val, (opt_wrap, btn) in getattr(self, 'practice_choice_widgets', {}).items():
            btn.unbind("<Enter>")
            btn.unbind("<Leave>")
            btn.configure(state="disabled")
            if choice_val == current_q['target']:
                opt_wrap.configure(highlightbackground=ACCENT_GREEN)
                btn.configure(bg="#132B08", disabledforeground=ACCENT_GREEN)
            elif choice_val == user_ans and not is_correct:
                opt_wrap.configure(highlightbackground=ACCENT_RED)
                btn.configure(bg="#2D0A0A", disabledforeground=ACCENT_RED)
            else:
                btn.configure(disabledforeground=TEXT_MUTED)

        if is_correct:
            play_sound("correct")
            self.practice_correct += 1
            self.practice_queue.pop(0)

            self.feedback_banner.configure(bg="#132B08", highlightthickness=2, highlightbackground=ACCENT_GREEN)
            f_left = tk.Frame(self.feedback_banner, bg="#132B08")
            f_left.pack(side="left", padx=20, pady=10)
            tk.Label(f_left, text="🎉 MANTAP! JAWABANMU BENAR", font=("Helvetica", 12, "bold"), fg=ACCENT_GREEN, bg="#132B08").pack(anchor="w")
            tk.Label(f_left, text=current_q['explanation'], font=("Helvetica", 10), fg=TEXT_MAIN, bg="#132B08").pack(anchor="w")

            btn_cont = tk.Button(self.feedback_banner, text="Lanjut ➔", font=("Helvetica", 11, "bold"), fg="#131F24", bg=ACCENT_GREEN, activebackground=ACCENT_GREEN_DARK, bd=0, padx=22, pady=9, cursor="hand2", command=self.show_next_question)
            btn_cont.pack(side="right", padx=20)
        else:
            play_sound("wrong")
            self.practice_mistakes += 1

            can_continue = self._consume_life_and_check()
            self.lbl_prac_lives.configure(text=f"💖 {self.data_mgr.user.get('lives', 0)}")
            if not can_continue:
                self.show_level_detail(next(l for l in LEVELS if l['id'] == self.active_stage['level_id']))
                return

            # DUOLINGO RULE: Soal salah diulang di akhir antrean!
            wrong_q = self.practice_queue.pop(0)
            self.practice_queue.append(wrong_q)

            self.feedback_banner.configure(bg="#2D0A0A", highlightthickness=2, highlightbackground=ACCENT_RED)
            f_left = tk.Frame(self.feedback_banner, bg="#2D0A0A")
            f_left.pack(side="left", padx=20, pady=10)
            tk.Label(f_left, text="❌ KURANG TEPAT (Akan Diulang di Akhir)", font=("Helvetica", 12, "bold"), fg=ACCENT_RED, bg="#2D0A0A").pack(anchor="w")
            tk.Label(f_left, text=f"Jawaban yang benar: {current_q['target']}\n{current_q['explanation']}", font=("Helvetica", 9), fg=TEXT_MAIN, bg="#2D0A0A", wraplength=680, justify="left").pack(anchor="w")

            btn_cont = tk.Button(self.feedback_banner, text="Mengerti ➔", font=("Helvetica", 11, "bold"), fg="#FFFFFF", bg=ACCENT_RED, activebackground="#EA2B2B", bd=0, padx=22, pady=9, cursor="hand2", command=self.show_next_question)
            btn_cont.pack(side="right", padx=20)

    def finish_guided_practice(self):
        play_sound("victory")
        is_perf = (self.practice_mistakes == 0)
        use_boost = (self.data_mgr.user['inventory'].get('double_coin', 0) > 0)
        if use_boost:
            self.data_mgr.user['inventory']['double_coin'] -= 1

        earned_xp, earned_coins, new_unlocked = self.data_mgr.complete_stage(self.active_stage['id'], is_perfect=is_perf, use_booster=use_boost)
        self.refresh_header_stats()

        msg = f"🎉 SELAMAT! Anda menuntaskan {self.active_stage['title']}!\n\n"
        msg += f"Hadiah yang didapat:\n"
        msg += f"⚡ +{earned_xp} XP\n"
        msg += f"🪙 +{earned_coins} Koin\n"

        if new_unlocked:
            msg += f"\n🃏 KARTU BARU TERBUKA DI FLASHCARD: [ {', '.join(new_unlocked)} ]!\n"

        if is_perf:
            msg += "\n🌟 SEMPURNA! Menyelesaikan stage tanpa satu pun kesalahan!"

        messagebox.showinfo("Stage Selesai!", msg)
        self.show_level_detail(next(l for l in LEVELS if l['id'] == self.active_stage['level_id']))

    # 4. SIMULATOR REKONSTRUKSI ISYARAT (Interactive Hand Pose Builder)
    def _reset_sim_controls(self):
        self.sim_hands_var.set(1)
        self.sim_index_var.set("lurus")
        self.sim_thumb_var.set("terbuka")
        self.sim_others_var.set("tekuk")
        self.sim_contact_var.set("tidak_ada")

    def _on_hands_changed(self):
        if hasattr(self, 'cb_contact') and self.cb_contact.winfo_exists():
            if self.sim_hands_var.get() == 1:
                self.sim_contact_var.set("tidak_ada")
                self.cb_contact.configure(state="disabled")
            else:
                self.cb_contact.configure(state="readonly")
        self.update_canvas_preview()

    def start_simulator_stage(self, stage):
        self.stop_timer()
        if not self._ensure_lives_to_play():
            return
        self.active_stage = stage
        self.target_letters = list(stage.get('camera_targets', ['A', 'B', 'C']))
        if not self.target_letters:
            self.target_letters = ['A', 'B', 'C']
        self.current_target_idx = 0
        self.time_left = 35
        self.hint_revealed = False
        self.sim_reset_hint_per_letter = True
        self._reset_sim_controls()

        self.render_simulator_ui(f"🖐️ {stage['title']} (Simulator Rekonstruksi)")

    def start_spell_own_name(self, stage):
        self.stop_timer()
        if not self._ensure_lives_to_play():
            return
        name_input = simpledialog.askstring("Eja Nama Sendiri", "Masukkan nama Anda (huruf A-Z) untuk dieja di simulator:", initialvalue=self.data_mgr.user.get('username', 'BUDI'))
        if not name_input:
            return
        
        clean_name = [c.upper() for c in name_input if c.isalpha()]
        if not clean_name:
            clean_name = ['B', 'U', 'D', 'I']

        self.active_stage = stage
        self.target_letters = clean_name
        self.current_target_idx = 0
        self.time_left = 40
        self.hint_revealed = True
        self.sim_reset_hint_per_letter = False
        self._reset_sim_controls()

        self.render_simulator_ui(f"🎓 Stage 10: Ujian Mengeja Nama Sendiri [{ ''.join(clean_name) }]")

    def start_final_exam(self, stage):
        self.stop_timer()
        if not self._ensure_lives_to_play():
            return
        self.active_stage = stage
        self.target_letters = ['B', 'I', 'S', 'I', 'N', 'D', 'O']
        self.current_target_idx = 0
        self.time_left = 45
        self.hint_revealed = True
        self.sim_reset_hint_per_letter = False
        self._reset_sim_controls()
        self.render_simulator_ui("🎓 UJIAN AKHIR KELULUSAN MASTER DUOBASINDO")

    def render_simulator_ui(self, title_text):
        self.stop_timer()
        self._clear_content()

        ch_frame = tk.Frame(self.content_area, bg=BG_DARK)
        ch_frame.pack(fill="both", expand=True, padx=25, pady=20)

        # Header Bar
        top_bar = tk.Frame(ch_frame, bg=BG_DARK)
        top_bar.pack(fill="x", pady=(0, 10))

        btn_back = tk.Button(top_bar, text="← Kembali", font=("Helvetica", 10, "bold"), fg=TEXT_MAIN, bg=BG_CARD, bd=0, padx=12, pady=5, cursor="hand2", command=lambda: self.show_level_detail(next(l for l in LEVELS if l['id'] == self.active_stage['level_id'])))
        btn_back.pack(side="left")

        tk.Label(top_bar, text=title_text, font=("Helvetica", 13, "bold"), fg=ACCENT_GREEN, bg=BG_DARK).pack(side="left", padx=15)

        body_frame = tk.Frame(ch_frame, bg=BG_DARK)
        body_frame.pack(fill="both", expand=True)

        # Bagian Kiri: Video Peragaan Asli + Status Konfigurasi Sendi
        self.sim_box = tk.Frame(body_frame, bg="#0F172A", highlightthickness=2, highlightbackground=BORDER_COL)
        self.sim_box.pack(side="left", fill="both", expand=True, padx=(0, 15))

        tk.Label(self.sim_box, text="🎥 VIDEO PERAGAAN ASLI BISINDO", font=("Segoe UI", 10, "bold"), fg=ACCENT_BLUE, bg="#0F172A").pack(pady=(12, 4))

        self.sim_video_player = VideoGifPlayer(self.sim_box, bg="#0F172A")
        self.sim_video_player.pack(fill="both", expand=True, padx=12, pady=6)

        self.sim_status_bar = tk.Frame(self.sim_box, bg=BG_CARD, padx=14, pady=10, highlightthickness=1, highlightbackground=BORDER_COL)
        self.sim_status_bar.pack(fill="x", side="bottom", padx=12, pady=(4, 12))
        self.lbl_sim_cfg = tk.Label(self.sim_status_bar, text="⚙️ Atur parameter sendi tangan sesuai video di atas", font=("Segoe UI", 9, "bold"), fg=TEXT_MAIN, bg=BG_CARD, justify="left")
        self.lbl_sim_cfg.pack(anchor="w")
        self.lbl_sim_valid = tk.Label(self.sim_status_bar, text="Cocokkan jumlah tangan, telunjuk, jempol, jari lain, dan kontak.", font=("Segoe UI", 8), fg=TEXT_MUTED, bg=BG_CARD, justify="left")
        self.lbl_sim_valid.pack(anchor="w", pady=(2, 0))

        # Bagian Kanan: Panel Kontrol & Aturan Isyarat
        ctrl_panel = tk.Frame(body_frame, bg=BG_CARD, width=420, highlightthickness=1, highlightbackground=BORDER_COL, padx=20, pady=15)
        ctrl_panel.pack(side="right", fill="y")
        ctrl_panel.pack_propagate(False)

        # Target Display
        tk.Label(ctrl_panel, text="TARGET REKONSTRUKSI ISYARAT:", font=("Helvetica", 9, "bold"), fg=TEXT_MUTED, bg=BG_CARD).pack(anchor="w")
        self.lbl_target_big = tk.Label(ctrl_panel, text="?", font=("Helvetica", 38, "bold"), fg=ACCENT_GREEN, bg=BG_CARD)
        self.lbl_target_big.pack(anchor="w")

        self.lbl_target_meta = tk.Label(ctrl_panel, text="Info isyarat", font=("Helvetica", 9), fg=TEXT_MAIN, bg=BG_CARD)
        self.lbl_target_meta.pack(anchor="w")

        self.lbl_timer = tk.Label(ctrl_panel, text="⏱️ Waktu: 35s", font=("Helvetica", 11, "bold"), fg=ACCENT_GOLD, bg=BG_CARD)
        self.lbl_timer.pack(anchor="w", pady=(6, 4))

        # Kontrol Konfigurasi Jari Tangan
        tk.Label(ctrl_panel, text="Atur Parameter Sendi Tangan:", font=("Helvetica", 10, "bold"), fg=ACCENT_BLUE, bg=BG_CARD).pack(anchor="w", pady=(8, 4))

        # 1. Jumlah Tangan
        f_h = tk.Frame(ctrl_panel, bg=BG_CARD)
        f_h.pack(fill="x", pady=2)
        tk.Label(f_h, text="Jumlah Tangan:", font=("Helvetica", 8, "bold"), fg=TEXT_MUTED, bg=BG_CARD, width=15, anchor="w").pack(side="left")
        tk.Radiobutton(f_h, text="1 Tangan", variable=self.sim_hands_var, value=1, bg=BG_CARD, fg=TEXT_MAIN, selectcolor=BG_CARD_LIGHT, activebackground=BG_CARD, activeforeground=TEXT_MAIN, command=self._on_hands_changed).pack(side="left")
        tk.Radiobutton(f_h, text="2 Tangan", variable=self.sim_hands_var, value=2, bg=BG_CARD, fg=TEXT_MAIN, selectcolor=BG_CARD_LIGHT, activebackground=BG_CARD, activeforeground=TEXT_MAIN, command=self._on_hands_changed).pack(side="left", padx=10)

        # 2. Jari Telunjuk
        f_i = tk.Frame(ctrl_panel, bg=BG_CARD)
        f_i.pack(fill="x", pady=2)
        tk.Label(f_i, text="Jari Telunjuk:", font=("Helvetica", 8, "bold"), fg=TEXT_MUTED, bg=BG_CARD, width=15, anchor="w").pack(side="left")
        cb_i = ttk.Combobox(f_i, textvariable=self.sim_index_var, values=["lurus", "melengkung", "tekuk", "mendatar"], state="readonly", width=14)
        cb_i.pack(side="left")
        cb_i.bind("<<ComboboxSelected>>", lambda e: self.update_canvas_preview())

        # 3. Ibu Jari (Jempol)
        f_t = tk.Frame(ctrl_panel, bg=BG_CARD)
        f_t.pack(fill="x", pady=2)
        tk.Label(f_t, text="Ibu Jari (Jempol):", font=("Helvetica", 8, "bold"), fg=TEXT_MUTED, bg=BG_CARD, width=15, anchor="w").pack(side="left")
        cb_t = ttk.Combobox(f_t, textvariable=self.sim_thumb_var, values=["terbuka", "tekuk", "melengkung"], state="readonly", width=14)
        cb_t.pack(side="left")
        cb_t.bind("<<ComboboxSelected>>", lambda e: self.update_canvas_preview())

        # 4. Jari Lainnya
        f_o = tk.Frame(ctrl_panel, bg=BG_CARD)
        f_o.pack(fill="x", pady=2)
        tk.Label(f_o, text="Jari Lain (Tengah+):", font=("Helvetica", 8, "bold"), fg=TEXT_MUTED, bg=BG_CARD, width=15, anchor="w").pack(side="left")
        cb_o = ttk.Combobox(f_o, textvariable=self.sim_others_var, values=["tekuk", "lurus", "melengkung"], state="readonly", width=14)
        cb_o.pack(side="left")
        cb_o.bind("<<ComboboxSelected>>", lambda e: self.update_canvas_preview())

        # 5. Titik Kontak 2 Tangan
        f_c = tk.Frame(ctrl_panel, bg=BG_CARD)
        f_c.pack(fill="x", pady=2)
        tk.Label(f_c, text="Kontak 2 Tangan:", font=("Helvetica", 8, "bold"), fg=TEXT_MUTED, bg=BG_CARD, width=15, anchor="w").pack(side="left")
        self.cb_contact = ttk.Combobox(f_c, textvariable=self.sim_contact_var, values=["tidak_ada", "ujung_bertemu", "menempel", "menyilang"], state="disabled" if self.sim_hands_var.get() == 1 else "readonly", width=14)
        self.cb_contact.pack(side="left")
        self.cb_contact.bind("<<ComboboxSelected>>", lambda e: self.update_canvas_preview())

        # Hint Box
        self.hint_box = tk.Frame(ctrl_panel, bg="#0F2733", highlightthickness=1, highlightbackground=ACCENT_BLUE, padx=10, pady=8)
        self.hint_box.pack(fill="x", pady=10)
        self.lbl_hint_text = tk.Label(self.hint_box, text="💡 Tips: Gunakan petunjuk untuk mencocokkan bentuk tangan.", font=("Helvetica", 8), fg=TEXT_MAIN, bg="#0F2733", wraplength=350, justify="left")
        self.lbl_hint_text.pack(anchor="w")

        # Tombol Uji Konfigurasi & Power Up
        btn_test = tk.Button(ctrl_panel, text="UJI KONFIGURASI ISYARAT 🎯", font=("Helvetica", 11, "bold"), fg="#131F24", bg=ACCENT_GREEN, activebackground=ACCENT_GREEN_DARK, activeforeground="#FFFFFF", bd=0, padx=14, pady=9, cursor="hand2", command=self.verify_sim_configuration)
        btn_test.pack(fill="x", pady=(5, 8))

        pwr_frame = tk.Frame(ctrl_panel, bg=BG_CARD)
        pwr_frame.pack(fill="x")

        u_inv = self.data_mgr.user['inventory']
        self.btn_sim_hint = tk.Button(pwr_frame, text=f"💡 Hint ({u_inv.get('hint', 0)})", font=("Helvetica", 8, "bold"), fg=TEXT_MAIN, bg=BG_CARD_LIGHT, bd=0, padx=8, pady=5, cursor="hand2", command=self.use_sim_hint)
        self.btn_sim_hint.pack(side="left", padx=(0, 6))
        self.btn_sim_time = tk.Button(pwr_frame, text=f"⏱️ +15s ({u_inv.get('time_extender', 0)})", font=("Helvetica", 8, "bold"), fg=TEXT_MAIN, bg=BG_CARD_LIGHT, bd=0, padx=8, pady=5, cursor="hand2", command=self.use_sim_time)
        self.btn_sim_time.pack(side="left")

        self.update_sim_target_display()
        self.run_timer()

    def update_canvas_preview(self, is_success=False):
        h_count = self.sim_hands_var.get()
        idx_p = self.sim_index_var.get()
        thb_p = self.sim_thumb_var.get()
        oth_p = self.sim_others_var.get()
        con_p = self.sim_contact_var.get() if h_count == 2 else "tidak_ada"

        if hasattr(self, 'sim_box') and self.sim_box.winfo_exists():
            self.sim_box.configure(highlightbackground=ACCENT_GREEN if is_success else BORDER_COL)
        if hasattr(self, 'lbl_sim_cfg') and self.lbl_sim_cfg.winfo_exists():
            self.lbl_sim_cfg.configure(
                text=f"Konfigurasi Dipilih: {h_count} Tangan  •  Telunjuk: {idx_p}  •  Jempol: {thb_p}  •  Lain: {oth_p}  •  Kontak: {con_p}",
                fg=ACCENT_GREEN if is_success else TEXT_MAIN
            )
        if hasattr(self, 'lbl_sim_valid') and self.lbl_sim_valid.winfo_exists():
            if is_success:
                self.lbl_sim_valid.configure(text="✅ Konfigurasi Tervalidasi Sesuai Kaidah BISINDO!", fg=ACCENT_GREEN)
            else:
                self.lbl_sim_valid.configure(text="⚙️ Sesuaikan kontrol di samping agar cocok dengan video peragaan, lalu klik Uji Konfigurasi.", fg=TEXT_MUTED)

    def update_sim_target_display(self):
        if self.current_target_idx >= len(self.target_letters):
            self.finish_simulator_stage()
            return

        target_char = self.target_letters[self.current_target_idx]
        info = ALL_LETTERS.get(target_char, {})

        self.lbl_target_big.configure(text=target_char)
        self.lbl_target_meta.configure(text=f"Huruf {self.current_target_idx + 1} dari {len(self.target_letters)}  •  Kategori: {info.get('category', '-')}")

        if self.hint_revealed:
            self.lbl_hint_text.configure(text=f"💡 Tips: {info.get('tips', info.get('desc', ''))}")
        else:
            self.lbl_hint_text.configure(text="💡 Gunakan power-up Hint untuk membuka konfigurasi detail!")

        if hasattr(self, 'sim_video_player') and self.sim_video_player.winfo_exists():
            self.sim_video_player.load_video(target_char)
        self.update_canvas_preview(is_success=False)

    def verify_sim_configuration(self):
        target_char = self.target_letters[self.current_target_idx]
        rule = POSE_RULES.get(target_char, {'hands': 1, 'index': 'lurus', 'thumb': 'tekuk', 'others': 'tekuk', 'contact': 'tidak_ada'})

        user_h = self.sim_hands_var.get()
        user_i = self.sim_index_var.get()
        user_t = self.sim_thumb_var.get()
        user_o = self.sim_others_var.get()
        user_c = self.sim_contact_var.get()

        # Aturan Kecocokan Rule-Based Pattern Matching
        match_hands = (user_h == rule['hands'])
        match_index = (user_i == rule['index'])
        match_thumb = (user_t == rule['thumb'])
        match_others = (user_o == rule['others'])
        match_contact = (user_c == rule['contact']) if rule['hands'] == 2 else True

        self.stop_timer()
        if match_hands and match_index and match_thumb and match_others and match_contact:
            play_sound("correct")
            self.update_canvas_preview(is_success=True)

            messagebox.showinfo("Isyarat Benar! 🎉", f"Hebat! Konfigurasi isyarat untuk Huruf '{target_char}' tepat sekali!\n\n{ALL_LETTERS[target_char]['desc']}")
            self.current_target_idx += 1
            self.time_left = 30
            if self.sim_reset_hint_per_letter:
                self.hint_revealed = False
            self.update_sim_target_display()
            if self.current_target_idx < len(self.target_letters):
                self.run_timer()
        else:
            play_sound("wrong")
            can_continue = self._consume_life_and_check()
            if not can_continue:
                self.show_level_detail(next(l for l in LEVELS if l['id'] == self.active_stage['level_id']))
                return

            hint_msg = f"Konfigurasi belum tepat untuk Huruf '{target_char}':\n"
            if not match_hands:
                hint_msg += f"- Jumlah tangan harusnya: {rule['hands']} Tangan\n"
            if not match_index:
                hint_msg += f"- Jari telunjuk harusnya: {rule['index']}\n"
            if not match_thumb:
                hint_msg += f"- Ibu jari (jempol) harusnya: {rule['thumb']}\n"
            if not match_others:
                hint_msg += f"- Jari lainnya harusnya: {rule['others']}\n"
            if not match_contact and rule['hands'] == 2:
                hint_msg += f"- Titik kontak harusnya: {rule['contact']}\n"

            hint_msg += f"\nTips: {ALL_LETTERS[target_char]['tips']}"
            messagebox.showwarning("Konfigurasi Belum Tepat", hint_msg)
            self.run_timer()

    def use_sim_hint(self):
        if self.data_mgr.use_powerup('hint'):
            self.hint_revealed = True
            play_sound("buy")
            self.refresh_header_stats()
            if hasattr(self, 'btn_sim_hint') and self.btn_sim_hint.winfo_exists():
                self.btn_sim_hint.configure(text=f"💡 Hint ({self.data_mgr.user['inventory'].get('hint', 0)})")

            # Set langsung kontrol ke jawaban yang benar
            target_char = self.target_letters[self.current_target_idx]
            rule = POSE_RULES.get(target_char)
            if rule:
                self.sim_hands_var.set(rule['hands'])
                self._on_hands_changed()
                self.sim_index_var.set(rule['index'])
                self.sim_thumb_var.set(rule['thumb'])
                self.sim_others_var.set(rule['others'])
                self.sim_contact_var.set(rule['contact'])
                self.update_canvas_preview()

            self.update_sim_target_display()
        else:
            messagebox.showinfo("Toko", "Power-Up Hint habis! Anda dapat membelinya di Toko dengan koin.")

    def use_sim_time(self):
        if self.data_mgr.use_powerup('time_extender'):
            self.time_left += 15
            play_sound("buy")
            self.refresh_header_stats()
            if hasattr(self, 'btn_sim_time') and self.btn_sim_time.winfo_exists():
                self.btn_sim_time.configure(text=f"⏱️ +15s ({self.data_mgr.user['inventory'].get('time_extender', 0)})")
            self.lbl_timer.configure(text=f"⏱️ Waktu: {self.time_left}s (+15s)")
        else:
            messagebox.showinfo("Toko", "Power-Up Ekstra Waktu habis! Anda dapat membelinya di Toko dengan koin.")

    def run_timer(self):
        self.stop_timer()
        if hasattr(self, 'lbl_timer') and self.lbl_timer.winfo_exists():
            if self.time_left > 0:
                self.time_left -= 1
                color = ACCENT_RED if self.time_left <= 8 else ACCENT_GOLD
                self.lbl_timer.configure(text=f"⏱️ Waktu: {self.time_left}s", fg=color)
                self.timer_id = self.root.after(1000, self.run_timer)
            else:
                play_sound("wrong")
                can_continue = self._consume_life_and_check()
                if can_continue:
                    messagebox.showwarning("Waktu Habis", f"Waktu habis! Nyawa berkurang 1. Sisa nyawa: {self.data_mgr.user['lives']}.")
                    self.time_left = 30
                    self.run_timer()
                else:
                    self.show_level_detail(next(l for l in LEVELS if l['id'] == self.active_stage['level_id']))

    def stop_timer(self):
        if self.timer_id:
            try:
                self.root.after_cancel(self.timer_id)
            except Exception:
                pass
            self.timer_id = None

    def finish_simulator_stage(self):
        self.stop_timer()
        play_sound("victory")

        use_boost = (self.data_mgr.user['inventory'].get('double_coin', 0) > 0)
        if use_boost:
            self.data_mgr.user['inventory']['double_coin'] -= 1

        earned_xp, earned_coins, new_unlocked = self.data_mgr.complete_stage(self.active_stage['id'], use_booster=use_boost, is_camera=True)
        self.refresh_header_stats()

        if self.active_stage['type'] == 'certificate':
            lvl_obj = next(l for l in LEVELS if l['id'] == self.active_stage['level_id'])
            self.show_graduation_certificate(on_close=lambda: self.show_level_detail(lvl_obj))
        else:
            msg = f"🎉 HEBAT! Anda berhasil menuntaskan {self.active_stage['title']} di Simulator Isyarat!\n\n"
            msg += f"Hadiah yang didapat:\n"
            msg += f"⚡ +{earned_xp} XP\n"
            msg += f"🪙 +{earned_coins} Koin"
            if use_boost:
                msg += "\n💰 Bonus Double Reward (2x) aktif!"
            messagebox.showinfo("Tantangan Selesai!", msg)
            self.show_level_detail(next(l for l in LEVELS if l['id'] == self.active_stage['level_id']))

    def show_graduation_certificate(self, on_close=None):
        u = self.data_mgr.user
        username = (u.get('username') or 'Siswa DuoBasindo').strip()
        nim = (u.get('nim') or '').strip()

        cert_win = tk.Toplevel(self.root)
        cert_win.title(f"🎓 Sertifikat Kelulusan DuoBasindo - {username}")
        cert_win.geometry("850x655")
        cert_win.configure(bg=BG_DARK)
        cert_win.resizable(False, False)

        # Center modal cleanly
        cert_win.update_idletasks()
        sx = (cert_win.winfo_screenwidth() // 2) - 425
        sy = max(10, (cert_win.winfo_screenheight() // 2) - 335)
        cert_win.geometry(f"850x655+{sx}+{sy}")

        def _close():
            cert_win.destroy()
            if on_close:
                on_close()

        cert_win.protocol("WM_DELETE_WINDOW", _close)

        # Footer tombol tutup (pack duluan di bottom agar selalu terlihat)
        foot_bar = tk.Frame(cert_win, bg=BG_CARD, padx=18, pady=10, highlightthickness=1, highlightbackground=BORDER_COL)
        foot_bar.pack(side="bottom", fill="x")

        tk.Label(
            foot_bar,
            text=f"🎓 Penerima Sertifikat: {username}  •  Diterbitkan {datetime.date.today().strftime('%d/%m/%Y')}",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_GOLD,
            bg=BG_CARD
        ).pack(side="left")

        tk.Button(
            foot_bar,
            text="Tutup & Rayakan! 🎊",
            font=("Segoe UI", 10, "bold"),
            fg="#131F24",
            bg=ACCENT_GOLD,
            activebackground="#E6AC00",
            bd=0,
            padx=18,
            pady=6,
            cursor="hand2",
            command=_close
        ).pack(side="right")

        tpl_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sertifikat_template.png")
        if os.path.exists(tpl_path):
            try:
                tpl_img = tk.PhotoImage(file=tpl_path)
                cert_win._cert_tpl_img = tpl_img
                cw, ch = tpl_img.width(), tpl_img.height()

                cv = tk.Canvas(cert_win, width=cw, height=ch, bg=BG_DARK, highlightthickness=0)
                cv.pack(pady=(12, 6))
                cv.create_image(cw // 2, ch // 2, image=tpl_img)

                # Sesuaikan ukuran font otomatis agar nama panjang tetap muat rapi di area kosong
                cx = cw // 2
                cy_name = int(ch * 0.40)  # ~232px pada tinggi 580px
                max_name_w = int(cw * 0.50)  # ~410px agar tidak menyentuh medali emas kanan
                f_size = 28
                name_font = tkfont.Font(family="Georgia", size=f_size, weight="bold", slant="italic")
                while f_size > 15 and name_font.measure(username) > max_name_w:
                    f_size -= 1
                    name_font.configure(size=f_size)

                # Shadow halus + teks emas krem agar menyatu dengan desain sertifikat
                cv.create_text(cx + 2, cy_name + 2, text=username, font=name_font, fill="#071633")
                cv.create_text(cx, cy_name, text=username, font=name_font, fill="#FFE596")

                if nim and nim != '-':
                    cv.create_text(
                        cx, cy_name + 34,
                        text=f"NIM: {nim}",
                        font=("Georgia", 10, "bold"),
                        fill="#D7E5FF"
                    )

                cv.create_text(
                    cx, int(ch * 0.862),
                    text=f"Issued: {datetime.date.today().strftime('%d %B %Y')}",
                    font=("Georgia", 8, "italic"),
                    fill="#D7B56D"
                )
                cert_win._cert_canvas = cv
                return
            except Exception:
                pass

        # Fallback bila template PNG tidak ditemukan
        cf = tk.Frame(cert_win, bg=BG_CARD, highlightthickness=3, highlightbackground=ACCENT_GOLD, padx=40, pady=28)
        cf.pack(fill="both", expand=True, padx=25, pady=25)
        tk.Label(cf, text="🎓 SERTIFIKAT KELULUSAN RESMI 🎓", font=("Segoe UI", 20, "bold"), fg=ACCENT_GOLD, bg=BG_CARD).pack(pady=(10, 5))
        tk.Label(cf, text="Dengan bangga diberikan kepada:", font=("Segoe UI", 11, "italic"), fg=TEXT_MAIN, bg=BG_CARD).pack(pady=(22, 5))
        tk.Label(cf, text=username, font=("Georgia", 26, "bold"), fg=ACCENT_GREEN, bg=BG_CARD).pack(pady=(0, 15))

    # 5. SCREEN: GALERI VIDEO PERAGAAN ASLI BISINDO (DIPISAH PER SUBJEK)
    def render_sandbox_screen(self):
        self._clear_content()
        if not hasattr(self, 'sandbox_subject'):
            self.sandbox_subject = 'abjad'

        subjects = [
            ('abjad', '🔤 Abjad', ACCENT_GREEN, None),
            ('angka', '🔢 Angka', '#1CB0F6', {'Angka'}),
            ('salam', '🤝 Salam', '#FF9600', {'Salam'}),
            ('keluarga', '👨‍👩‍👧 Keluarga', '#CE82FF', {'Keluarga'}),
            ('aktivitas', '🏃 Aktivitas', '#FFC800', {'Aktivitas'}),
            ('kuliner', '🍲 Kuliner', '#FF4B4B', {'Kuliner'}),
            ('waktu', '⏰ Waktu', '#00CD9C', {'Waktu'}),
            ('tempat', '🚗 Tempat', '#2B70C9', {'Tempat', 'Transportasi', 'Bantuan'}),
            ('emosi', '🎭 Emosi', '#FF86D0', {'Emosi'}),
            ('dialog', '💬 Dialog', '#58CC02', {'Dialog'}),
        ]
        subj_map = {k: (label, col, cats) for k, label, col, cats in subjects}
        if self.sandbox_subject not in subj_map:
            self.sandbox_subject = 'abjad'
        cur_label, cur_col, cur_cats = subj_map[self.sandbox_subject]

        h_frame = tk.Frame(self.content_area, bg=BG_DARK)
        h_frame.pack(fill="x", padx=28, pady=(16, 6))
        tk.Label(h_frame, text="🎥 Video Peragaan Asli BISINDO (Per Subjek)", font=("Segoe UI", 17, "bold"), fg=TEXT_MAIN, bg=BG_DARK).pack(anchor="w")
        tk.Label(h_frame, text="Pilih subjek pembelajaran di bawah untuk menonton video peragaan BISINDO yang jernih!", font=("Segoe UI", 9), fg=TEXT_MUTED, bg=BG_DARK).pack(anchor="w")

        # Bar Pilihan Subjek (2 baris x 5 kolom agar rapi & tidak penuh)
        subj_bar = tk.Frame(self.content_area, bg=BG_DARK)
        subj_bar.pack(fill="x", padx=28, pady=(4, 8))
        for col_i in range(5):
            subj_bar.grid_columnconfigure(col_i, weight=1)

        for idx, (s_key, s_lbl, s_col, _cats) in enumerate(subjects):
            is_act = (s_key == self.sandbox_subject)
            btn_s = tk.Button(
                subj_bar,
                text=s_lbl,
                font=("Segoe UI", 9, "bold"),
                fg=self._contrast_fg(s_col) if is_act else TEXT_MAIN,
                bg=s_col if is_act else BG_CARD,
                activebackground=BG_CARD_LIGHT,
                bd=0,
                pady=6,
                cursor="hand2",
                command=lambda sk=s_key: self._switch_sandbox_mode(sk)
            )
            btn_s.grid(row=idx // 5, column=idx % 5, padx=3, pady=3, sticky="ew")

        body_frame = tk.Frame(self.content_area, bg=BG_DARK)
        body_frame.pack(fill="both", expand=True, padx=28, pady=(4, 14))

        # Kontrol Samping Kanan (pack lebih dulu agar ukuran stabil)
        ctrl_panel = tk.Frame(body_frame, bg=BG_CARD, width=330, highlightthickness=1, highlightbackground=BORDER_COL, padx=14, pady=12)
        ctrl_panel.pack(side="right", fill="y")
        ctrl_panel.pack_propagate(False)

        # Panel Kiri: Video Player
        sim_box = tk.Frame(body_frame, bg="#0F172A", highlightthickness=2, highlightbackground=cur_col)
        sim_box.pack(side="left", fill="both", expand=True, padx=(0, 14))

        self.sandbox_video_player = VideoGifPlayer(sim_box, bg="#0F172A")
        self.sandbox_video_player.pack(fill="both", expand=True)

        # Info Box Item Terpilih (pack di bottom ctrl_panel agar tidak terpotong)
        self.sb_info_box = tk.Frame(ctrl_panel, bg="#0F2733", highlightthickness=1, highlightbackground=cur_col, padx=10, pady=8)
        self.sb_info_box.pack(side="bottom", fill="x", pady=(8, 0))

        self.lbl_sb_title = tk.Label(self.sb_info_box, text="", font=("Segoe UI", 11, "bold"), fg=cur_col, bg="#0F2733")
        self.lbl_sb_title.pack(anchor="w")
        self.lbl_sb_desc = tk.Label(self.sb_info_box, text="", font=("Segoe UI", 9), fg=TEXT_MAIN, bg="#0F2733", wraplength=290, justify="left")
        self.lbl_sb_desc.pack(anchor="w", pady=(2, 2))
        self.lbl_sb_tips = tk.Label(self.sb_info_box, text="", font=("Segoe UI", 8, "italic"), fg=ACCENT_GOLD, bg="#0F2733", wraplength=290, justify="left")
        self.lbl_sb_tips.pack(anchor="w")

        self.sandbox_target = 'A'
        self.letter_btns = {}

        if self.sandbox_subject == 'abjad':
            tk.Label(ctrl_panel, text="ABJAD BISINDO (26 VIDEO):", font=("Segoe UI", 9, "bold"), fg=cur_col, bg=BG_CARD).pack(anchor="w", pady=(0, 6))
            btn_grid = tk.Frame(ctrl_panel, bg=BG_CARD)
            btn_grid.pack(fill="x", pady=2)

            row, col = 0, 0
            for char in sorted(ALL_LETTERS.keys()):
                b = tk.Button(
                    btn_grid,
                    text=char,
                    font=("Segoe UI", 9, "bold"),
                    width=4,
                    fg="#131F24" if char == 'A' else TEXT_MAIN,
                    bg=BG_CARD_LIGHT if char != 'A' else cur_col,
                    bd=0,
                    pady=4,
                    cursor="hand2",
                    command=lambda c=char: self.select_sandbox_letter(c)
                )
                b.grid(row=row, column=col, padx=2, pady=2)
                self.letter_btns[char] = b
                col += 1
                if col > 5:
                    col = 0
                    row += 1
            self.select_sandbox_letter('A')
        else:
            vid_keys = [
                k for k, v in VOCAB_DATA.items()
                if v.get('cat') in cur_cats and duo_data.get_video_path(k)
            ]
            tk.Label(ctrl_panel, text=f"SUBJEK {cur_label.upper()} ({len(vid_keys)} VIDEO):", font=("Segoe UI", 9, "bold"), fg=cur_col, bg=BG_CARD).pack(anchor="w", pady=(0, 6))

            list_wrap = tk.Frame(ctrl_panel, bg=BG_CARD)
            list_wrap.pack(fill="both", expand=True)
            v_cv = tk.Canvas(list_wrap, bg=BG_CARD, highlightthickness=0)
            v_sb = ttk.Scrollbar(list_wrap, orient="vertical", command=v_cv.yview)
            v_inner = tk.Frame(v_cv, bg=BG_CARD)
            self._bind_scroll_canvas(v_cv, v_inner)
            v_cv.configure(yscrollcommand=v_sb.set)
            v_cv.pack(side="left", fill="both", expand=True)
            v_sb.pack(side="right", fill="y")

            for vkey in vid_keys:
                vinfo = VOCAB_DATA[vkey]
                b = tk.Button(
                    v_inner,
                    text=f"▶  {vinfo['title']}",
                    font=("Segoe UI", 9, "bold"),
                    fg=TEXT_MAIN,
                    bg=BG_CARD_LIGHT,
                    bd=0,
                    anchor="w",
                    padx=10,
                    pady=7,
                    cursor="hand2",
                    command=lambda k=vkey: self.select_sandbox_letter(k)
                )
                b.pack(fill="x", pady=2)
                self.letter_btns[vkey] = b

            if vid_keys:
                self.select_sandbox_letter(vid_keys[0])

    def _switch_sandbox_mode(self, mode):
        if mode == 'letters':
            mode = 'abjad'
        elif mode == 'vocab':
            mode = 'emosi'
        self.sandbox_subject = mode
        self.show_screen("sandbox")

    def select_sandbox_letter(self, char, redraw_only=False):
        self.sandbox_target = char
        if not redraw_only:
            subject_colors = {
                'abjad': ACCENT_GREEN, 'angka': '#1CB0F6', 'salam': '#FF9600',
                'keluarga': '#CE82FF', 'aktivitas': '#FFC800', 'kuliner': '#FF4B4B',
                'waktu': '#00CD9C', 'tempat': '#2B70C9', 'emosi': '#FF86D0', 'dialog': '#58CC02'
            }
            active_bg = subject_colors.get(getattr(self, 'sandbox_subject', 'abjad'), ACCENT_GREEN)
            active_fg = self._contrast_fg(active_bg)
            for c, btn in self.letter_btns.items():
                if btn.winfo_exists():
                    btn.configure(bg=active_bg if c == char else BG_CARD_LIGHT, fg=active_fg if c == char else TEXT_MAIN)

            if char in ALL_LETTERS:
                info = ALL_LETTERS[char]
                self.lbl_sb_title.configure(text=f"{info['title']} ({info['category']})")
            else:
                info = VOCAB_DATA.get(char, {'title': char, 'desc': '-', 'tips': '-', 'cat': 'BISINDO'})
                self.lbl_sb_title.configure(text=f"{info['title']} ({info.get('cat', 'BISINDO')})")

            self.lbl_sb_desc.configure(text=info['desc'])
            self.lbl_sb_tips.configure(text=f"💡 Tips: {info['tips']}")

        if hasattr(self, 'sandbox_video_player') and self.sandbox_video_player.winfo_exists():
            self.sandbox_video_player.load_video(char)

    # 6. SCREEN: FLASHCARDS PROGRESIF (TERPISAH PER SUBJEK)
    def render_flashcards_screen(self):
        self._clear_content()
        if not hasattr(self, 'fc_subject'):
            self.fc_subject = 'Semua'

        h_frame = tk.Frame(self.content_area, bg=BG_DARK)
        h_frame.pack(fill="x", padx=35, pady=(20, 8))
        tk.Label(h_frame, text="🃏 Flashcards Progresif BISINDO", font=("Segoe UI", 18, "bold"), fg=TEXT_MAIN, bg=BG_DARK).pack(anchor="w")
        tk.Label(h_frame, text="Kartu belajar per subjek dengan video peragaan asli!", font=("Segoe UI", 10), fg=TEXT_MUTED, bg=BG_DARK).pack(anchor="w")

        # Tab Mode Switcher (Abjad A-Z vs Kosakata per Subjek)
        tab_frame = tk.Frame(self.content_area, bg=BG_DARK)
        tab_frame.pack(fill="x", padx=35, pady=(4, 6))

        btn_let = tk.Button(tab_frame, text="🔤 Abjad A-Z", font=("Segoe UI", 10, "bold"), fg="#131F24" if self.fc_mode == 'letters' else TEXT_MAIN, bg=ACCENT_BLUE if self.fc_mode == 'letters' else BG_CARD, bd=0, padx=16, pady=6, cursor="hand2", command=lambda: self.switch_fc_mode('letters'))
        btn_let.pack(side="left", padx=(0, 8))

        btn_voc = tk.Button(tab_frame, text="📚 Kosakata Per Subjek", font=("Segoe UI", 10, "bold"), fg="#131F24" if self.fc_mode == 'vocab' else TEXT_MAIN, bg=ACCENT_PURPLE if self.fc_mode == 'vocab' else BG_CARD, bd=0, padx=16, pady=6, cursor="hand2", command=lambda: self.switch_fc_mode('vocab'))
        btn_voc.pack(side="left")

        if self.fc_mode == 'vocab':
            sub_row = tk.Frame(self.content_area, bg=BG_DARK)
            sub_row.pack(fill="x", padx=35, pady=(2, 6))
            fc_cats = ['Semua', 'Angka', 'Salam', 'Keluarga', 'Aktivitas', 'Kuliner', 'Waktu', 'Tempat', 'Transportasi', 'Emosi', 'Dialog']
            for cat in fc_cats:
                is_sel = (self.fc_subject == cat)
                tk.Button(
                    sub_row, text=cat, font=("Segoe UI", 8, "bold"),
                    fg="#131F24" if is_sel else TEXT_MUTED,
                    bg=ACCENT_GREEN if is_sel else BG_CARD,
                    bd=0, padx=9, pady=4, cursor="hand2",
                    command=lambda c=cat: self._switch_fc_subject(c)
                ).pack(side="left", padx=2)

        # Container Card
        self.fc_container = tk.Frame(self.content_area, bg=BG_DARK)
        self.fc_container.pack(fill="both", expand=True, padx=35, pady=10)
        self.render_current_flashcard()

    def _switch_fc_subject(self, cat):
        self.fc_subject = cat
        self.fc_idx = 0
        self.fc_flipped = False
        self.show_screen("flashcards")

    def switch_fc_mode(self, mode):
        self.fc_mode = mode
        self.fc_idx = 0
        self.fc_flipped = False
        self.show_screen("flashcards")

    def render_current_flashcard(self):
        for w in self.fc_container.winfo_children():
            w.destroy()

        if self.fc_mode == 'letters':
            unlocked = self.data_mgr.user.get('unlocked_letters', ['A', 'B', 'C', 'D', 'E'])
            unlocked_sorted = sorted(list(set(unlocked)))
            pool = [c for c in unlocked_sorted if c in ALL_LETTERS]
        else:
            subj = getattr(self, 'fc_subject', 'Semua')
            if subj == 'Semua':
                pool = list(VOCAB_DATA.keys())
            else:
                pool = [k for k, v in VOCAB_DATA.items() if v.get('cat') == subj]

        self.fc_pool_len = len(pool)
        if not pool:
            tk.Label(self.fc_container, text="Belum ada kartu yang terbuka. Selesaikan stage untuk membuka!", font=("Helvetica", 12), fg=TEXT_MUTED, bg=BG_DARK).pack(pady=40)
            return

        if self.fc_idx >= len(pool) or self.fc_idx < 0:
            self.fc_idx = 0

        key = pool[self.fc_idx]
        is_letter = (self.fc_mode == 'letters')
        info = ALL_LETTERS[key] if is_letter else VOCAB_DATA[key]

        # Card (dapat diklik langsung untuk membalik)
        card = tk.Frame(self.fc_container, bg=BG_CARD, highlightthickness=2, highlightbackground=ACCENT_BLUE if is_letter else ACCENT_PURPLE, padx=40, pady=32, cursor="hand2")
        card.pack(fill="both", expand=True)
        card.bind("<Button-1>", lambda e: self.flip_flashcard())

        lbl_cnt = tk.Label(card, text=f"Kartu {self.fc_idx + 1} dari {len(pool)}", font=("Helvetica", 10, "bold"), fg=TEXT_MUTED, bg=BG_CARD, cursor="hand2")
        lbl_cnt.pack(anchor="w")
        lbl_cnt.bind("<Button-1>", lambda e: self.flip_flashcard())

        if not self.fc_flipped:
            # SISI DEPAN
            l1 = tk.Label(card, text="[ SISI DEPAN • KLIK KARTU UNTUK MEMBALIK ]", font=("Helvetica", 9), fg=TEXT_MUTED, bg=BG_CARD, cursor="hand2")
            l1.pack(anchor="w", pady=(5, 20))
            disp_txt = info.get('title', key) if not is_letter else f"Huruf {key}"
            l2 = tk.Label(card, text=disp_txt, font=("Helvetica", 48, "bold"), fg=TEXT_MAIN, bg=BG_CARD, cursor="hand2")
            l2.pack(expand=True)
            l3 = tk.Label(card, text=f"Kategori: {info.get('category', info.get('cat', 'BISINDO'))}", font=("Helvetica", 12), fg=ACCENT_GOLD, bg=BG_CARD, cursor="hand2")
            l3.pack(expand=True)
            for lbl in (l1, l2, l3):
                lbl.bind("<Button-1>", lambda e: self.flip_flashcard())
        else:
            # SISI BELAKANG (Deskripsi Kiri + Video Peragaan Kanan)
            l1 = tk.Label(card, text="[ SISI BELAKANG • KLIK TEKS UNTUK MEMBALIK ]", font=("Segoe UI", 9), fg=ACCENT_GREEN, bg=BG_CARD, cursor="hand2")
            l1.pack(anchor="w", pady=(5, 8))
            l2 = tk.Label(card, text=info.get('title', key), font=("Segoe UI", 22, "bold"), fg=TEXT_MAIN, bg=BG_CARD, cursor="hand2")
            l2.pack(anchor="w")

            fc_body = tk.Frame(card, bg=BG_CARD)
            fc_body.pack(fill="both", expand=True, pady=(8, 0))

            if duo_data.get_video_path(key):
                fc_vid_box = tk.Frame(fc_body, bg="#0F172A", highlightthickness=2, highlightbackground=ACCENT_GREEN, width=445)
                fc_vid_box.pack(side="right", fill="y", padx=(16, 0))
                fc_vid_box.pack_propagate(False)
                fc_player = VideoGifPlayer(fc_vid_box, bg="#0F172A")
                fc_player.pack(fill="both", expand=True)
                fc_player.load_video(key)

            fc_left = tk.Frame(fc_body, bg=BG_CARD, cursor="hand2")
            fc_left.pack(side="left", fill="both", expand=True)

            f_desc = tk.Frame(fc_left, bg=BG_CARD, cursor="hand2")
            f_desc.pack(fill="x", pady=8)
            l3 = tk.Label(f_desc, text="🖐️ Deskripsi Bentuk:", font=("Segoe UI", 10, "bold"), fg=ACCENT_BLUE, bg=BG_CARD, cursor="hand2")
            l3.pack(anchor="w")
            l4 = tk.Label(f_desc, text=info.get('desc', '-'), font=("Segoe UI", 11), fg=TEXT_MAIN, bg=BG_CARD, justify="left", cursor="hand2")
            l4.pack(anchor="w")

            f_tips = tk.Frame(fc_left, bg="#0F2733", padx=12, pady=10, highlightthickness=1, highlightbackground=ACCENT_BLUE, cursor="hand2")
            f_tips.pack(fill="x", pady=10)
            l5 = tk.Label(f_tips, text="💡 Tips Kontak:", font=("Segoe UI", 9, "bold"), fg=ACCENT_GOLD, bg="#0F2733", cursor="hand2")
            l5.pack(anchor="w")
            l6 = tk.Label(f_tips, text=info.get('tips', '-'), font=("Segoe UI", 10), fg=TEXT_MAIN, bg="#0F2733", justify="left", cursor="hand2")
            l6.pack(anchor="w")

            fc_left.bind("<Configure>", lambda e: (l4.configure(wraplength=max(220, e.width - 20)), l6.configure(wraplength=max(200, e.width - 40))))
            for w_item in (l1, l2, fc_left, f_desc, l3, l4, f_tips, l5, l6):
                w_item.bind("<Button-1>", lambda e: self.flip_flashcard())

        # Tombol Navigasi Bawah
        bot_bar = tk.Frame(card, bg=BG_CARD)
        bot_bar.pack(side="bottom", fill="x", pady=(20, 0))

        btn_prev = tk.Button(bot_bar, text="◀ Sebelumnya", font=("Helvetica", 10, "bold"), fg=TEXT_MAIN, bg=BG_CARD_LIGHT, bd=0, padx=16, pady=8, cursor="hand2", command=self.prev_flashcard)
        btn_prev.pack(side="left")

        btn_flip = tk.Button(bot_bar, text="🔄 Balik Kartu", font=("Helvetica", 10, "bold"), fg="#131F24", bg=ACCENT_GOLD, activebackground="#E6AC00", bd=0, padx=22, pady=8, cursor="hand2", command=self.flip_flashcard)
        btn_flip.pack(side="left", padx=15)

        btn_next = tk.Button(bot_bar, text="Berikutnya ▶", font=("Helvetica", 10, "bold"), fg=TEXT_MAIN, bg=BG_CARD_LIGHT, bd=0, padx=16, pady=8, cursor="hand2", command=self.next_flashcard)
        btn_next.pack(side="right")

    def flip_flashcard(self):
        self.fc_flipped = not self.fc_flipped
        self.render_current_flashcard()

    def next_flashcard(self):
        if self.fc_pool_len > 0:
            self.fc_idx = (self.fc_idx + 1) % self.fc_pool_len
        self.fc_flipped = False
        self.render_current_flashcard()

    def prev_flashcard(self):
        if self.fc_pool_len > 0:
            self.fc_idx = (self.fc_idx - 1) % self.fc_pool_len
        self.fc_flipped = False
        self.render_current_flashcard()

    # 7. SCREEN: TOKO POWER-UP
    def render_shop_screen(self):
        self._clear_content()
        h_frame = tk.Frame(self.content_area, bg=BG_DARK)
        h_frame.pack(fill="x", padx=35, pady=(20, 10))
        tk.Label(h_frame, text="🏪 Toko Power-Up DuoBasindo", font=("Segoe UI", 18, "bold"), fg=TEXT_MAIN, bg=BG_DARK).pack(anchor="w")
        tk.Label(h_frame, text="Gunakan koin hasil belajar untuk membeli item peningkat performa!", font=("Segoe UI", 10), fg=TEXT_MUTED, bg=BG_DARK).pack(anchor="w")

        canvas = tk.Canvas(self.content_area, bg=BG_DARK, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_area, orient="vertical", command=canvas.yview)
        body_frame = tk.Frame(canvas, bg=BG_DARK)

        self._bind_scroll_canvas(canvas, body_frame)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=(35, 0), pady=10)
        scrollbar.pack(side="right", fill="y", padx=(0, 20), pady=10)

        u = self.data_mgr.user
        cur_lives = int(u.get('lives', 5))

        for key, item in SHOP_ITEMS.items():
            qty = u['inventory'].get(key, 0)

            card = tk.Frame(body_frame, bg=BG_CARD, highlightthickness=1, highlightbackground=BORDER_COL, padx=18, pady=14)
            card.pack(fill="x", pady=6)

            tk.Label(card, text=item['icon'], font=("Segoe UI Emoji", 20), fg=ACCENT_GOLD, bg=BG_CARD).pack(side="left", padx=(0, 14))

            # Pack tombol kanan lebih dulu agar tidak terpotong
            f_act = tk.Frame(card, bg=BG_CARD)
            f_act.pack(side="right", padx=(10, 0))

            tk.Label(f_act, text=f"Dimiliki: {qty}", font=("Segoe UI", 9, "bold"), fg=ACCENT_BLUE, bg=BG_CARD).pack(anchor="e", pady=(0, 6))

            btn_row = tk.Frame(f_act, bg=BG_CARD)
            btn_row.pack(anchor="e")

            if key == 'extra_life' and qty > 0 and cur_lives < 5:
                tk.Button(
                    btn_row,
                    text="Pakai (+1 💖)",
                    font=("Segoe UI", 9, "bold"),
                    fg="#131F24",
                    bg=ACCENT_GREEN,
                    activebackground=ACCENT_GREEN_DARK,
                    bd=0,
                    padx=12,
                    pady=6,
                    cursor="hand2",
                    command=self.use_shop_extra_life
                ).pack(side="left", padx=(0, 6))

            btn_buy = tk.Button(
                btn_row,
                text=f"Beli 🪙 {item['price']}",
                font=("Segoe UI", 10, "bold"),
                fg="#131F24",
                bg=ACCENT_GOLD,
                activebackground="#E6AC00",
                bd=0,
                padx=16,
                pady=6,
                cursor="hand2",
                command=lambda k=key: self.buy_shop_item(k)
            )
            btn_buy.pack(side="left")

            f_info = tk.Frame(card, bg=BG_CARD)
            f_info.pack(side="left", fill="both", expand=True)

            tk.Label(f_info, text=item['name'], font=("Segoe UI", 12, "bold"), fg=TEXT_MAIN, bg=BG_CARD).pack(anchor="w")
            lbl_s_desc = tk.Label(f_info, text=item['desc'], font=("Segoe UI", 9), fg=TEXT_MUTED, bg=BG_CARD, justify="left")
            lbl_s_desc.pack(anchor="w", pady=(2, 0))
            f_info.bind("<Configure>", lambda e, lbl=lbl_s_desc: lbl.configure(wraplength=max(200, e.width - 10)))

        if cur_lives == 0 and u['inventory'].get('extra_life', 0) == 0 and u.get('coins', 0) < 25:
            rec_card = tk.Frame(body_frame, bg="#132B08", highlightthickness=1, highlightbackground=ACCENT_GREEN, padx=20, pady=12)
            rec_card.pack(fill="x", pady=8)
            tk.Button(rec_card, text="Pulihkan +1 💖", font=("Segoe UI", 9, "bold"), fg="#131F24", bg=ACCENT_GREEN, bd=0, padx=14, pady=6, cursor="hand2", command=self.recover_free_life).pack(side="right", padx=(10, 0))
            tk.Label(rec_card, text="💖 Nyawa 0 & Koin Belum Cukup: Pulihkan +1 nyawa gratis agar bisa lanjut belajar!", font=("Segoe UI", 10, "bold"), fg=ACCENT_GREEN, bg="#132B08").pack(side="left")

    def use_shop_extra_life(self):
        ok, msg = self.data_mgr.use_extra_life()
        if ok:
            play_sound("buy")
            self.refresh_header_stats()
            messagebox.showinfo("Nyawa Pulih 💖", msg)
            self.show_screen("shop")
        else:
            messagebox.showwarning("Info", msg)

    def recover_free_life(self):
        self.data_mgr.user['lives'] = 1
        self.data_mgr.save_user()
        play_sound("buy")
        self.refresh_header_stats()
        self.show_screen("shop")

    def buy_shop_item(self, item_key):
        success, msg = self.data_mgr.buy_item(item_key)
        if success:
            play_sound("buy")
            self.refresh_header_stats()
            messagebox.showinfo("Toko", msg)
            self.show_screen("shop")
        else:
            play_sound("wrong")
            messagebox.showwarning("Toko", msg)

    # 8. SCREEN: LEADERBOARD (Peringkat Liga Lokal)
    def render_leaderboard_screen(self):
        self._clear_content()
        h_frame = tk.Frame(self.content_area, bg=BG_DARK)
        h_frame.pack(fill="x", padx=35, pady=(20, 10))

        top_h = tk.Frame(h_frame, bg=BG_DARK)
        top_h.pack(fill="x")

        tk.Label(top_h, text="🏆 Papan Peringkat Lokal • Liga Siswa (Perangkat Ini)", font=("Helvetica", 17, "bold"), fg=TEXT_MAIN, bg=BG_DARK).pack(side="left")

        btn_act_frame = tk.Frame(top_h, bg=BG_DARK)
        btn_act_frame.pack(side="right")

        btn_add_user = tk.Button(
            btn_act_frame,
            text="➕ Tambah Siswa Baru",
            font=("Helvetica", 9, "bold"),
            fg="#131F24",
            bg=ACCENT_GREEN,
            activebackground=ACCENT_GREEN_DARK,
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=lambda: self.show_login_dialog(initial_tab="create")
        )
        btn_add_user.pack(side="left", padx=5)

        btn_switch = tk.Button(
            btn_act_frame,
            text="🔄 Ganti Akun / Login",
            font=("Helvetica", 9, "bold"),
            fg=TEXT_MAIN,
            bg=BG_CARD_LIGHT,
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=lambda: self.show_login_dialog(initial_tab="select")
        )
        btn_switch.pack(side="left")

        sub_txt = "Peringkat dihitung secara otomatis dari seluruh akun siswa lokal yang terdaftar di perangkat ini. Selesaikan stage untuk menaikkan peringkat!"
        tk.Label(h_frame, text=sub_txt, font=("Helvetica", 9), fg=TEXT_MUTED, bg=BG_DARK).pack(anchor="w", pady=(4, 0))

        # Scrollable container for players
        canvas = tk.Canvas(self.content_area, bg=BG_DARK, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_area, orient="vertical", command=canvas.yview)
        body_frame = tk.Frame(canvas, bg=BG_DARK)

        self._bind_scroll_canvas(canvas, body_frame)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=(35, 0), pady=10)
        scrollbar.pack(side="right", fill="y", padx=(0, 20), pady=10)

        ranked = self.data_mgr.get_ranked_leaderboard()

        for player in ranked:
            is_me = (player['name'] == self.data_mgr.user['username'])
            card_bg = "#1A2E26" if is_me else BG_CARD
            card_bd = ACCENT_GREEN if is_me else BORDER_COL

            card = tk.Frame(body_frame, bg=card_bg, highlightthickness=2 if is_me else 1, highlightbackground=card_bd, padx=20, pady=12)
            card.pack(fill="x", pady=5)

            # Rank Badge
            rank_str = f"#{player['rank']}"
            if player['rank'] == 1:
                rank_str = "🥇 1"
            elif player['rank'] == 2:
                rank_str = "🥈 2"
            elif player['rank'] == 3:
                rank_str = "🥉 3"

            tk.Label(card, text=rank_str, font=("Segoe UI", 12, "bold"), fg=ACCENT_GOLD if player['rank'] <= 3 else TEXT_MUTED, bg=card_bg, width=5, anchor="w").pack(side="left")

            # Avatar
            tk.Label(card, text=player.get('avatar', '🧑‍💻'), font=("Segoe UI Emoji", 16), fg=TEXT_MAIN, bg=card_bg).pack(side="left", padx=6)

            # Kanan: Quick Switch Button & Stats dipack lebih dulu agar tidak terpotong
            if not is_me:
                btn_quick = tk.Button(
                    card,
                    text="Masuk Akun Ini →",
                    font=("Segoe UI", 8, "bold"),
                    fg="#FFFFFF",
                    bg=BG_CARD_LIGHT,
                    activebackground=ACCENT_BLUE,
                    bd=0,
                    padx=10,
                    pady=4,
                    cursor="hand2",
                    command=lambda u=player['name']: self.quick_switch_user(u)
                )
                btn_quick.pack(side="right", padx=(10, 0))
            else:
                tk.Label(card, text="✓ Aktif", font=("Segoe UI", 9, "bold"), fg=ACCENT_GREEN, bg=card_bg).pack(side="right", padx=(10, 0))

            tk.Label(card, text=f"⚡ {player['xp']} XP", font=("Segoe UI", 11, "bold"), fg=ACCENT_BLUE, bg=card_bg).pack(side="right", padx=10)
            tk.Label(card, text=f"🔥 {player['streak']} Hari", font=("Segoe UI", 9, "bold"), fg=ACCENT_FLAME, bg=card_bg).pack(side="right", padx=10)
            tk.Label(card, text=f"📚 {player.get('stages_completed', 0)} Stage", font=("Segoe UI", 9), fg=TEXT_MUTED, bg=card_bg).pack(side="right", padx=8)

            # Name and Role
            f_names = tk.Frame(card, bg=card_bg)
            f_names.pack(side="left", fill="x", expand=True, padx=8)

            name_title = f"{player['name']}  ★ (Akun Anda)" if is_me else player['name']
            tk.Label(f_names, text=name_title, font=("Segoe UI", 11, "bold" if is_me else "normal"), fg=ACCENT_GREEN if is_me else TEXT_MAIN, bg=card_bg, anchor="w").pack(anchor="w")

            detail_role = player.get('role', 'Siswa Lokal')
            if player.get('nim') and player['nim'] != '-':
                detail_role += f" • NIM: {player['nim']}"
            tk.Label(f_names, text=detail_role, font=("Segoe UI", 8), fg=TEXT_MUTED, bg=card_bg, anchor="w").pack(anchor="w")

    def quick_switch_user(self, username):
        ok, msg = self.data_mgr.switch_user(username)
        if ok:
            self.fc_idx = 0
            self.fc_flipped = False
            play_sound("buy")
            self.refresh_header_stats()
            self.show_screen("leaderboard")
            messagebox.showinfo("Profil Berganti", f"Sekarang Anda aktif sebagai {username}!\nSeluruh progres dan perolehan XP akan tersimpan pada akun ini.")

    # MODAL: DIALOG LOGIN & MANAJEMEN AKUN SISWA LOKAL
    def show_login_dialog(self, initial_tab="select"):
        dialog = tk.Toplevel(self.root)
        dialog.title("🔑 Sistem Login & Manajemen Profil Siswa Lokal - DuoBasindo")
        dialog.geometry("680x640")
        dialog.configure(bg=BG_DARK)
        dialog.transient(self.root)
        dialog.grab_set()

        # Center modal
        dialog.update_idletasks()
        w = dialog.winfo_width()
        h = dialog.winfo_height()
        x = (dialog.winfo_screenwidth() // 2) - (w // 2)
        y = (dialog.winfo_screenheight() // 2) - (h // 2)
        dialog.geometry(f"{w}x{h}+{x}+{y}")

        # Header Dialog
        d_head = tk.Frame(dialog, bg=BG_CARD, padx=25, pady=16, highlightthickness=1, highlightbackground=ACCENT_GREEN)
        d_head.pack(fill="x")

        top_row = tk.Frame(d_head, bg=BG_CARD)
        top_row.pack(fill="x")
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "logo_bisindo_transparent.png")
        if os.path.exists(logo_path):
            try:
                raw_dlg = tk.PhotoImage(file=logo_path)
                dialog._dlg_logo = raw_dlg.subsample(10, 10)
                tk.Label(top_row, image=dialog._dlg_logo, bg=BG_CARD).pack(side="left")
            except Exception:
                tk.Label(top_row, text="🖐️", font=("Helvetica", 20), bg=BG_CARD).pack(side="left")
        else:
            tk.Label(top_row, text="🖐️", font=("Helvetica", 20), bg=BG_CARD).pack(side="left")
        tk.Label(top_row, text="Manajemen Akun Siswa (Lokal Perangkat)", font=("Helvetica", 14, "bold"), fg=ACCENT_GREEN, bg=BG_CARD).pack(side="left", padx=10)

        tk.Label(d_head, text="Akun disimpan secara lokal pada perangkat ini. Setiap siswa memiliki progress belajar, XP, nyawa, dan peringkat masing-masing.", font=("Helvetica", 9), fg=TEXT_MUTED, bg=BG_CARD, wraplength=620, justify="left").pack(anchor="w", pady=(5, 0))

        # Tab Navigation
        tab_bar = tk.Frame(dialog, bg=BG_DARK, pady=10)
        tab_bar.pack(fill="x", padx=25)

        tab_container = tk.Frame(dialog, bg=BG_DARK)
        tab_container.pack(fill="both", expand=True, padx=25, pady=(0, 15))

        btn_tab_select = tk.Button(tab_bar, text="📋 Pilih Akun Terdaftar", font=("Helvetica", 10, "bold"), bd=0, padx=16, pady=8, cursor="hand2")
        btn_tab_select.pack(side="left", padx=(0, 6))

        btn_tab_create = tk.Button(tab_bar, text="➕ Buat Akun Siswa Baru", font=("Helvetica", 10, "bold"), bd=0, padx=16, pady=8, cursor="hand2")
        btn_tab_create.pack(side="left")

        def activate_tab(tab_name):
            for w in tab_container.winfo_children():
                w.destroy()

            if tab_name == "select":
                btn_tab_select.configure(bg=ACCENT_GREEN, fg="#131F24")
                btn_tab_create.configure(bg=BG_CARD, fg=TEXT_MUTED)
                render_select_tab()
            else:
                btn_tab_create.configure(bg=ACCENT_GREEN, fg="#131F24")
                btn_tab_select.configure(bg=BG_CARD, fg=TEXT_MUTED)
                render_create_tab()

        btn_tab_select.configure(command=lambda: activate_tab("select"))
        btn_tab_create.configure(command=lambda: activate_tab("create"))

        # --- TAB 1: PILIH AKUN TERDAFTAR ---
        def render_select_tab():
            lbl_title = tk.Label(tab_container, text=f"Daftar Akun Siswa di Perangkat Ini ({len(self.data_mgr.local_users)} Akun):", font=("Helvetica", 10, "bold"), fg=TEXT_MAIN, bg=BG_DARK)
            lbl_title.pack(anchor="w", pady=(0, 8))

            canvas = tk.Canvas(tab_container, bg=BG_DARK, highlightthickness=0)
            scrollbar = ttk.Scrollbar(tab_container, orient="vertical", command=canvas.yview)
            list_frame = tk.Frame(canvas, bg=BG_DARK)

            list_win = canvas.create_window((0, 0), window=list_frame, anchor="nw")
            list_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.bind("<Configure>", lambda e: canvas.itemconfigure(list_win, width=max(200, e.width - 10)))
            canvas.configure(yscrollcommand=scrollbar.set)

            def _dlg_wheel(e):
                if canvas.winfo_exists():
                    bbox = canvas.bbox("all")
                    if bbox and (bbox[3] - bbox[1]) > canvas.winfo_height():
                        canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
            dialog.bind("<MouseWheel>", _dlg_wheel)

            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")

            sorted_accounts = sorted(self.data_mgr.local_users.values(), key=lambda x: x.get('xp', 0), reverse=True)

            for u in sorted_accounts:
                uname = u.get('username')
                is_active = (uname == self.data_mgr.user.get('username'))
                card_bg = "#1A2E26" if is_active else BG_CARD
                card_bd = ACCENT_GREEN if is_active else BORDER_COL

                c = tk.Frame(list_frame, bg=card_bg, highlightthickness=2 if is_active else 1, highlightbackground=card_bd, padx=15, pady=10)
                c.pack(fill="x", pady=4)

                # Avatar
                tk.Label(c, text=u.get('avatar', '🧑‍💻'), font=("Segoe UI Emoji", 16), fg=TEXT_MAIN, bg=card_bg).pack(side="left", padx=5)

                # Action button (pack kanan lebih dulu)
                if is_active:
                    tk.Label(c, text="✓ Sedang Digunakan", font=("Segoe UI", 9, "bold"), fg=ACCENT_GREEN, bg=card_bg).pack(side="right", padx=8)
                else:
                    if len(self.data_mgr.local_users) > 1:
                        tk.Button(
                            c,
                            text="🗑️",
                            font=("Segoe UI Emoji", 9),
                            fg=ACCENT_RED,
                            bg=BG_CARD_LIGHT,
                            bd=0,
                            padx=7,
                            pady=5,
                            cursor="hand2",
                            command=lambda name=uname: do_delete_user(name)
                        ).pack(side="right", padx=(4, 0))
                    btn_login = tk.Button(
                        c,
                        text="Pilih & Masuk →",
                        font=("Segoe UI", 9, "bold"),
                        fg="#131F24",
                        bg=ACCENT_BLUE,
                        bd=0,
                        padx=12,
                        pady=5,
                        cursor="hand2",
                        command=lambda name=uname: do_switch_user(name)
                    )
                    btn_login.pack(side="right", padx=5)

                # Stats di kartu
                tk.Label(c, text=f"⚡ {u.get('xp', 0)} XP", font=("Segoe UI", 10, "bold"), fg=ACCENT_BLUE, bg=card_bg).pack(side="right", padx=8)
                tk.Label(c, text=f"🔥 {u.get('streak', 1)} Hari", font=("Segoe UI", 8), fg=ACCENT_FLAME, bg=card_bg).pack(side="right", padx=6)

                # Info
                f_inf = tk.Frame(c, bg=card_bg)
                f_inf.pack(side="left", fill="x", expand=True, padx=8)

                u_title = f"{uname}  ★ (Aktif)" if is_active else uname
                tk.Label(f_inf, text=u_title, font=("Segoe UI", 10, "bold"), fg=ACCENT_GREEN if is_active else TEXT_MAIN, bg=card_bg, anchor="w").pack(anchor="w")

                r_txt = u.get('role', 'Siswa')
                if u.get('nim') and u['nim'] != '-':
                    r_txt += f" • NIM: {u['nim']}"
                tk.Label(f_inf, text=r_txt, font=("Segoe UI", 8), fg=TEXT_MUTED, bg=card_bg, anchor="w").pack(anchor="w")

        def do_delete_user(name):
            if messagebox.askyesno("Hapus Akun Lokal", f"Hapus akun '{name}' dari perangkat ini?", parent=dialog):
                ok, msg = self.data_mgr.delete_user(name)
                if ok:
                    activate_tab("select")
                    self.show_screen(self.current_screen_name)
                else:
                    messagebox.showwarning("Gagal", msg, parent=dialog)

        def do_switch_user(name):
            ok, msg = self.data_mgr.switch_user(name)
            if ok:
                self.fc_idx = 0
                self.fc_flipped = False
                play_sound("buy")
                self.refresh_header_stats()
                self.show_screen(self.current_screen_name)
                dialog.destroy()
                messagebox.showinfo("Berhasil Masuk", f"Selamat datang kembali, {name}!\nSeluruh perolehan XP dan pencapaian Anda akan tersimpan.")

        # --- TAB 2: BUAT AKUN BARU ---
        def render_create_tab():
            f_form = tk.Frame(tab_container, bg=BG_CARD, padx=25, pady=18, highlightthickness=1, highlightbackground=BORDER_COL)
            f_form.pack(fill="both", expand=True)

            tk.Label(f_form, text="📝 Formulir Pendaftaran Siswa Baru (Lokal)", font=("Helvetica", 12, "bold"), fg=TEXT_MAIN, bg=BG_CARD).pack(anchor="w", pady=(0, 12))

            # Nama Field
            tk.Label(f_form, text="Nama Lengkap Siswa *", font=("Helvetica", 9, "bold"), fg=TEXT_MUTED, bg=BG_CARD).pack(anchor="w")
            entry_name = tk.Entry(f_form, font=("Helvetica", 11), bg=BG_DARK, fg="#FFFFFF", insertbackground="#FFFFFF", relief="flat", highlightthickness=1, highlightbackground=BORDER_COL)
            entry_name.pack(fill="x", pady=(4, 10), ipady=5)
            entry_name.focus_set()

            # NIM Field
            tk.Label(f_form, text="NIM / ID Mahasiswa (Opsional)", font=("Helvetica", 9, "bold"), fg=TEXT_MUTED, bg=BG_CARD).pack(anchor="w")
            entry_nim = tk.Entry(f_form, font=("Helvetica", 11), bg=BG_DARK, fg="#FFFFFF", insertbackground="#FFFFFF", relief="flat", highlightthickness=1, highlightbackground=BORDER_COL)
            entry_nim.pack(fill="x", pady=(4, 12), ipady=5)

            # Avatar Selection (2x6 grid agar aman di berbagai DPI scaling)
            tk.Label(f_form, text="Pilih Karakter Avatar:", font=("Helvetica", 9, "bold"), fg=TEXT_MUTED, bg=BG_CARD).pack(anchor="w")

            avatar_list = ['🧑‍💻', '🎓', '👑', '🌟', '🚀', '🦁', '🦊', '🦉', '🐱', '🎮', '🐼', '🤖']
            selected_avatar = tk.StringVar(value='🧑‍💻')

            avatar_grid = tk.Frame(f_form, bg=BG_CARD)
            avatar_grid.pack(anchor="w", pady=(6, 14))

            avatar_buttons = {}
            for idx_av, av in enumerate(avatar_list):
                b = tk.Button(
                    avatar_grid,
                    text=av,
                    font=("Segoe UI Emoji", 14),
                    fg=TEXT_MAIN,
                    bg=BG_DARK,
                    bd=0,
                    padx=8,
                    pady=4,
                    cursor="hand2"
                )
                b.grid(row=idx_av // 6, column=idx_av % 6, padx=3, pady=3)

                def make_sel(a=av, btn=b):
                    selected_avatar.set(a)
                    for k, other_btn in avatar_buttons.items():
                        if k == a:
                            other_btn.configure(bg=ACCENT_GREEN)
                        else:
                            other_btn.configure(bg=BG_DARK)

                b.configure(command=make_sel)
                avatar_buttons[av] = b

            avatar_buttons['🧑‍💻'].configure(bg=ACCENT_GREEN)

            # Error Label
            lbl_err = tk.Label(f_form, text="", font=("Helvetica", 9), fg=ACCENT_RED, bg=BG_CARD)
            lbl_err.pack(anchor="w", pady=(0, 6))

            # Action Submit
            def submit_create():
                val_name = entry_name.get().strip()
                val_nim = entry_nim.get().strip()
                val_avatar = selected_avatar.get()

                if not val_name:
                    lbl_err.configure(text="⚠️ Nama siswa tidak boleh kosong!")
                    return

                ok, msg = self.data_mgr.create_user(val_name, avatar=val_avatar, nim=val_nim)
                if not ok:
                    lbl_err.configure(text=f"⚠️ {msg}")
                    return

                self.fc_idx = 0
                self.fc_flipped = False
                play_sound("buy")
                self.refresh_header_stats()
                self.show_screen(self.current_screen_name)
                dialog.destroy()
                messagebox.showinfo("Selamat Datang!", f"Akun '{val_name}' berhasil dibuat!\nSekarang Anda telah aktif dan dapat mulai belajar.")

            entry_name.bind("<Return>", lambda e: submit_create())
            entry_nim.bind("<Return>", lambda e: submit_create())

            btn_submit = tk.Button(
                f_form,
                text="✨ Buat Akun & Masuk Sekarang",
                font=("Helvetica", 11, "bold"),
                fg="#131F24",
                bg=ACCENT_GREEN,
                activebackground=ACCENT_GREEN_DARK,
                bd=0,
                padx=20,
                pady=10,
                cursor="hand2",
                command=submit_create
            )
            btn_submit.pack(fill="x", pady=8)

        # Inisialisasi tab awal
        activate_tab(initial_tab)

    # 9. SCREEN: PENCAPAIAN (Achievements)
    def render_achievements_screen(self):
        self._clear_content()
        h_frame = tk.Frame(self.content_area, bg=BG_DARK)
        h_frame.pack(fill="x", padx=35, pady=(20, 10))
        tk.Label(h_frame, text="🎖️ Pencapaian & Lencana Penghargaan", font=("Segoe UI", 18, "bold"), fg=TEXT_MAIN, bg=BG_DARK).pack(anchor="w")
        tk.Label(h_frame, text="Selesaikan misi pencapaian untuk mengklaim koin hadiah!", font=("Segoe UI", 10), fg=TEXT_MUTED, bg=BG_DARK).pack(anchor="w")

        # Scrollable container
        canvas = tk.Canvas(self.content_area, bg=BG_DARK, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_area, orient="vertical", command=canvas.yview)
        scroll_ach = tk.Frame(canvas, bg=BG_DARK)

        self._bind_scroll_canvas(canvas, scroll_ach)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=(35, 0), pady=10)
        scrollbar.pack(side="right", fill="y", padx=(0, 20), pady=10)

        claimed = set(self.data_mgr.user.get('claimed_achievements', []))
        eligible = set(self.data_mgr.check_achievements())

        for key, ach in ACHIEVEMENTS.items():
            is_claimed = (key in claimed)
            can_claim = (key in eligible and not is_claimed)

            card_bg = BG_CARD if (is_claimed or can_claim) else "#0E171B"
            card_bd = ACCENT_GOLD if can_claim else (ACCENT_GREEN if is_claimed else "#1E2F36")

            card = tk.Frame(scroll_ach, bg=card_bg, highlightthickness=1, highlightbackground=card_bd, padx=18, pady=12)
            card.pack(fill="x", expand=True, pady=6)

            tk.Label(card, text=ach['icon'], font=("Segoe UI Emoji", 20), fg=ACCENT_GOLD if can_claim else (ACCENT_GREEN if is_claimed else TEXT_MAIN), bg=card_bg).pack(side="left", padx=(0, 14))

            # Pack tombol kanan lebih dulu agar tidak pernah terpotong
            f_btn = tk.Frame(card, bg=card_bg)
            f_btn.pack(side="right", padx=(10, 0))

            if is_claimed:
                tk.Label(f_btn, text="✅ Diklaim", font=("Segoe UI", 9, "bold"), fg=ACCENT_GREEN, bg=card_bg).pack()
            elif can_claim:
                btn_cl = tk.Button(
                    f_btn,
                    text=f"Klaim 🪙 +{ach['reward_coins']}",
                    font=("Segoe UI", 9, "bold"),
                    fg="#131F24",
                    bg=ACCENT_GOLD,
                    activebackground="#E6AC00",
                    bd=0,
                    padx=14,
                    pady=6,
                    cursor="hand2",
                    command=lambda k=key: self.claim_ach(k)
                )
                btn_cl.pack()
            else:
                tk.Label(f_btn, text=f"🪙 +{ach['reward_coins']}", font=("Segoe UI", 9, "bold"), fg=TEXT_MUTED, bg=card_bg).pack()

            f_info = tk.Frame(card, bg=card_bg)
            f_info.pack(side="left", fill="both", expand=True)

            tk.Label(f_info, text=ach['name'], font=("Segoe UI", 11, "bold"), fg=TEXT_MAIN if (is_claimed or can_claim) else TEXT_MUTED, bg=card_bg).pack(anchor="w")
            lbl_ach_desc = tk.Label(f_info, text=ach['desc'], font=("Segoe UI", 9), fg=TEXT_MUTED, bg=card_bg, justify="left")
            lbl_ach_desc.pack(anchor="w", pady=(2, 0))
            f_info.bind("<Configure>", lambda e, lbl=lbl_ach_desc: lbl.configure(wraplength=max(200, e.width - 10)))

    def claim_ach(self, ach_key):
        coins = self.data_mgr.claim_achievement(ach_key)
        if coins > 0:
            play_sound("buy")
            self.refresh_header_stats()
            messagebox.showinfo("Pencapaian", f"Selamat! Anda berhasil mengklaim hadiah +{coins} Koin!")
            self.show_screen("achievements")


def main():
    root = tk.Tk()
    app = DuoBisindoApp(root)
    root.mainloop()

if __name__ == '__main__':
    main()
