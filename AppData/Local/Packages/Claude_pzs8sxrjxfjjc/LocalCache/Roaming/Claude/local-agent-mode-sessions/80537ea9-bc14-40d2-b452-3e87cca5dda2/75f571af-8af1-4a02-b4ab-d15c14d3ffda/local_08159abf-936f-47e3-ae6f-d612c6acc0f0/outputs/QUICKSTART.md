# 🚀 快速開始指南

只需5分鐘即可運行應用！

## 前置要求

- ✅ Python 3.8+
- ✅ pip
- ✅ 5-10分鐘的時間

## 第一步：安裝依賴（2分鐘）

### Windows
```bash
# 1. 安裝poppler（PDF轉圖工具）
choco install poppler
# 或到此下載: https://blog.alivate.com.au/poppler-windows/

# 2. 安裝Python套件
pip install -r requirements.txt
```

### macOS
```bash
# 1. 安裝poppler
brew install poppler

# 2. 安裝Python套件
pip install -r requirements.txt
```

### Linux (Ubuntu/Debian)
```bash
# 1. 安裝poppler
sudo apt-get install poppler-utils

# 2. 安裝Python套件
pip install -r requirements.txt
```

## 第二步：運行應用（1分鐘）

```bash
python app.py
```

你會看到：
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

## 第三步：打開瀏覽器

訪問: **http://localhost:5000**

就這樣！🎉

---

## 使用步驟

### 1️⃣ 上傳PDF
- 拖放 `供應商PDF圖檔.pdf` 到上傳區域
- 或點擊「選擇檔案」

### 2️⃣ 新增供應商分類
- 點擊「新增供應商分類」
- 從下拉菜單選擇 `供應商A`

### 3️⃣ 選擇頁面
- 為 `供應商A` 勾選 `頁 1` 和 `頁 2`

### 4️⃣ 再添加一個供應商
- 點擊「新增供應商分類」
- 選擇 `供應商B`
- 勾選 `頁 3` 和 `頁 4`

### 5️⃣ 匯出下載
- 點擊「匯出壓縮檔」
- 自動下載 ZIP 檔案

### 📦 結果
```
supplier_pages_xxx.zip
├── 供應商A/
│   ├── page_1.jpg
│   └── page_2.jpg
└── 供應商B/
    ├── page_3.jpg
    └── page_4.jpg
```

---

## 常見問題

**Q: 出現「找不到poppler」？**
A: 需要安裝poppler-utils，見上面的安裝步驟

**Q: 埠口5000被占用？**
A: 修改 `app.py` 最後一行：
```python
app.run(debug=True, port=8000)  # 改為8000或其他埠口
```

**Q: 如何停止應用？**
A: 按 `CTRL+C`

**Q: 檔案太大？**
A: 在 `app.py` 中調整圖檔質量參數（第77行）：
```python
image.save(img_path, 'JPEG', quality=70)  # 降低質量
```

---

## 下一步

✨ **部署到網路** 見 README.md 的「部署到雲端」章節

✨ **自訂供應商列表** 編輯 `app.py` 第16-21行

✨ **調整頁面設計** 編輯 `templates/index.html`

---

## 需要幫助？

1. 檢查 README.md 的「疑難排解」章節
2. 確保Python版本 >= 3.8: `python --version`
3. 確保poppler已安裝: `pdfimages --version`

祝你使用愉快！🎊
