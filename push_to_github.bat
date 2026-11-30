@echo off
title Push DuoBasindo ke GitHub
cd /d "%~dp0"
if exist "realtime-bisindo-classification" cd realtime-bisindo-classification

echo ========================================================
echo        UPLOAD DUOBASINDO KE REPOSITORY GITHUB ANDA
echo ========================================================
echo.
echo URL Remote Saat Ini:
git remote -v
echo.
set /p REPO_URL="Masukkan URL Repository GitHub Anda (contoh: https://github.com/username/DuoBasindo.git): "

if not "%REPO_URL%"=="" (
    git remote set-url origin %REPO_URL%
    echo Remote origin berhasil diubah ke: %REPO_URL%
    echo.
    echo Sedang mengunggah proyek ke GitHub...
    git push -u origin main
    if %errorlevel% equ 0 (
        echo.
        echo [BERHASIL] Proyek DuoBasindo berhasil diupload ke GitHub!
        echo Sekarang Anda bisa membagikan link repository tersebut ke dosen dan teman.
    ) else (
        echo.
        echo [CATATAN] Jika diminta login, masukkan akun GitHub Anda di jendela browser yang muncul.
    )
) else (
    echo Tidak ada URL yang dimasukkan.
)

echo.
pause
