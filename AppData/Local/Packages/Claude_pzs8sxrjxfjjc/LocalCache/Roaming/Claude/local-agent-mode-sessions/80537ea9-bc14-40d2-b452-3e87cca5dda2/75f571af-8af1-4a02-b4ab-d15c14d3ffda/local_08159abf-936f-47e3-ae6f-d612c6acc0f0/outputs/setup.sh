#!/bin/bash
# PDF供應商分類工具 - 自動安裝腳本

echo "🚀 PDF供應商分類工具 - 快速設置"
echo "================================="

# 檢查Python
echo "✓ 檢查Python版本..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 找不到Python3，請先安裝Python 3.8+"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "  已安裝: Python $PYTHON_VERSION"

# 檢查poppler
echo "✓ 檢查poppler..."
if command -v pdfimages &> /dev/null; then
    echo "  ✓ poppler已安裝"
else
    echo "  ⚠️  poppler未安裝"
    echo "  請運行:"
    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo "    brew install poppler"
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "    sudo apt-get install poppler-utils"
    fi
fi

# 創建虛擬環境
echo "✓ 創建虛擬環境..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "  ✓ 虛擬環境已創建"
else
    echo "  ✓ 虛擬環境已存在"
fi

# 啟動虛擬環境
echo "✓ 啟動虛擬環境..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# 安裝依賴
echo "✓ 安裝Python依賴..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "================================="
echo "✨ 設置完成！"
echo "================================="
echo ""
echo "運行應用:"
echo "  python app.py"
echo ""
echo "然後訪問: http://localhost:5000"
echo ""
