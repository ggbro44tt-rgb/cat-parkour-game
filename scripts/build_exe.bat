@echo off
chcp 65001 >nul
echo === Sborka CatParkour.exe cherez PyInstaller ===

python -m pip install --upgrade pip pyinstaller
pyinstaller --noconfirm --onefile --windowed --name "CatParkour" src/cat_parkour.py

echo.
echo Gotovo! Ispolnyaemyy fayl nakhoditsya v: dist\CatParkour.exe
pause
