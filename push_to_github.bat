@echo off
title Push Update DuoBasindo ke GitHub
cd /d "%~dp0"
if exist "realtime-bisindo-classification" cd realtime-bisindo-classification

echo ========================================================
echo        PUSH UPDATE DUOBASINDO KE GITHUB
echo        Repo: https://github.com/Bayuuuuaj/DuoBasindo-UAS-DASPRO
echo ========================================================
echo.

git add -A
set /p COMMIT_MSG="Masukkan pesan update (kosongkan untuk default): "
if "%COMMIT_MSG%"=="" set COMMIT_MSG=update: perbaikan dan pembaruan progres DuoBasindo

git commit -m "%COMMIT_MSG%"
echo.
echo Mengunggah ke GitHub...
git push origin main

if %errorlevel% equ 0 (
    echo.
    echo ========================================================
    echo [BERHASIL] Update berhasil diunggah ke GitHub!
    echo Link: https://github.com/Bayuuuuaj/DuoBasindo-UAS-DASPRO
    echo ========================================================
) else (
    echo.
    echo [GAGAL] Terjadi kendala saat push ke GitHub.
)

echo.
pause
