@echo off
REM 停止所有 Python 進程並安裝依賴，然後運行改進版本

echo ===================================
echo PDF供應商分類工具 - 自動修復版
echo ===================================
echo.

echo ✓ 安裝 PyMuPDF...
pip install PyMuPDF --break-system-packages -q

echo.
echo ✓ 備份原始 app.py...
if exist app.py (
    ren app.py app_backup.py
)

echo.
echo ✓ 使用新版本...
ren app_fixed.py app.py

echo.
echo ✓ 啟動應用...
echo.
echo ===================================
echo   應用運行中！
echo   訪問: http://localhost:5000
echo   按 Ctrl+C 停止應用
echo ===================================
echo.

python app.py

pause
