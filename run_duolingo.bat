@echo off
title DuoBasindo - Platform Gamifikasi Bahasa Isyarat BISINDO
cd /d "%~dp0"

echo ========================================================
echo           MEMBUKA PLATFORM DUOBASINDO (UAS DASPRO)
echo ========================================================
echo Memuat kurikulum 100 stage & Virtual Hand Simulator...
echo 100%% Pure Python Standard Library (Tanpa MediaPipe / OpenCV)
echo.

python "app_duolingo.py"

if %errorlevel% neq 0 (
    echo.
    echo Terjadi kendala saat menjalankan DuoBasindo. Pastikan Python 3 sudah terpasang.
    pause
)
