@echo off

echo ========================================
echo BUILDING FLUX ASSIST
echo ========================================

cd /d %~dp0..

pyinstaller main.py ^
--name "Flux Assist" ^
--windowed ^
--onedir ^
--icon=assets/branding/icon.ico ^
--add-data "assets;assets"

echo.
echo ========================================
echo =========BUILD COMPLETE by Garv=========
echo ========================================

pause