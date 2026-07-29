@echo off
REM PDF供應商分類工具 - Windows自動安裝腳本

echo.
echo 🚀 PDF供應商分類工具 - 快速設置
echo ==================================
echo.

REM 檢查Python
echo ✓ 檢查Python版本...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 找不到Python，請先安裝Python 3.8+
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo   已安裝: Python %PYTHON_VERSION%

REM 檢查poppler
echo ✓ 檢查poppler...
where pdfimages >nul 2>&1
if errorlevel 1 (
    echo.
    echo   ⚠️  poppler未安裝
    echo   請先運行: choco install poppler
    echo   或從以下網址下載: https://blog.alivate.com.au/poppler-windows/
    echo.
)

REM 創建虛擬環境
echo ✓ 創建虛擬環境...
if not exist "venv" (
    python -m venv venv
    echo   ✓ 虛擬環境已創建
) else (
    echo   ✓ 虛擬環境已存在
)

REM 啟動虛擬環境
echo ✓ 啟動虛擬環境...
call venv\Scripts\activate.bat

REM 安裝依賴
echo ✓ 安裝Python依賴...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ==================================
echo ✨ 設置完成！
echo ==================================
echo.
echo 運行應用:
echo   python app.py
echo.
echo 然後訪問: http://localhost:5000
echo.
pause
