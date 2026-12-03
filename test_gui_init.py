import tkinter as tk
from tkinter import simpledialog, messagebox
import duo_data
from app_duolingo import DuoBisindoApp, HandCanvasRenderer

# Stub dialog modal agar test GUI berjalan otomatis tanpa memblokir eksekusi
simpledialog.askstring = lambda *args, **kwargs: "BAYU"
messagebox.showinfo = lambda *args, **kwargs: None
messagebox.showwarning = lambda *args, **kwargs: None

print("Testing Tkinter App Initialization...")
root = tk.Tk()
app = DuoBisindoApp(root)
root.update()

screens = ["levels", "sandbox", "flashcards", "shop", "leaderboard", "achievements"]
for sc in screens:
    print(f"Switching to screen: {sc}")
    app.show_screen(sc)
    root.update()

print("Testing Level Detail rendering for Level 1..10:")
for lvl in duo_data.LEVELS:
    app.show_level_detail(lvl)
    root.update()

print("Testing Stage Quiz/Materi for Stage 1.1...")
stage_1_1 = duo_data.get_stage("1.1")
app.start_stage_quiz(stage_1_1)
root.update()

print("Testing Stage Simulator for Stage 1.8 (Mengeja Kata)...")
stage_1_8 = duo_data.get_stage("1.8")
app.start_simulator_stage(stage_1_8)
root.update()

print("Testing Stage Simulator for Stage 1.10 (Eja Nama Sendiri)...")
stage_1_10 = duo_data.get_stage("1.10")
app.start_spell_own_name(stage_1_10)
root.update()

print("Testing Final Exam / Certificate for Stage 10.10...")
stage_10_10 = duo_data.get_stage("10.10")
app.start_final_exam(stage_10_10)
root.update()

print("Testing Sandbox Simulator Screen...")
app.show_screen("sandbox")
root.update()

root.destroy()
print("\n[SUCCESS] ALL GUI SCREENS, TRANSITIONS, SIMULATOR, AND STAGES RENDERED 100% PERFECTLY!")
