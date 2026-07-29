# 🎯 立即開始使用

歡迎使用 **PDF供應商分類工具**！

## 📁 你已獲得的文件

```
outputs/
├── START_HERE.md              ⬅️ 你正在看這個
├── QUICKSTART.md              📖 快速開始指南 (必讀)
├── README.md                  📚 完整文檔
├── ARCHITECTURE.md            🏗️ 系統架構說明
├── 功能演示.txt              🎬 功能與使用示例
│
├── app.py                     💻 後端應用 (Flask)
├── config.py                  ⚙️ 配置文件 (可選)
├── requirements.txt           📦 Python依賴
│
├── templates/
│   └── index.html            🎨 前端頁面 (HTML/CSS/JS)
│
├── setup.sh                  🐧 Linux/Mac自動安裝
├── setup.bat                 🪟 Windows自動安裝
│
└── 供應商PDF圖檔.pdf          📄 測試用PDF (4頁)
```

---

## ⚡ 最快5分鐘啟動

### 選擇你的系統

#### 🪟 Windows用戶
1. 雙擊 `setup.bat`
2. 等待安裝完成
3. 安裝完成後會自動打開提示
4. 運行: `python app.py`
5. 訪問: http://localhost:5000

#### 🍎 macOS 用戶
```bash
chmod +x setup.sh
./setup.sh
python app.py
# 訪問: http://localhost:5000
```

#### 🐧 Linux用戶
```bash
chmod +x setup.sh
./setup.sh
python app.py
# 訪問: http://localhost:5000
```

---

## 📚 文檔指南

| 文件 | 內容 | 何時閱讀 |
|------|------|---------|
| **QUICKSTART.md** | 快速安裝+使用 | 🔴 必讀！初次使用 |
| **功能演示.txt** | 功能說明+示例 | 📖 了解能做什麼 |
| **README.md** | 完整文檔+API | 🔧 遇到問題時 |
| **ARCHITECTURE.md** | 技術架構 | 👨‍💻 要修改代碼時 |
| **config.py** | 配置選項 | ⚙️ 自訂設置時 |

---

## 🚀 使用流程

```
1. 安裝依賴 (一次性)
   ↓
2. 啟動應用
   python app.py
   ↓
3. 打開瀏覽器
   http://localhost:5000
   ↓
4. 上傳PDF
   ↓
5. 分類頁面
   ↓
6. 匯出下載
   ✅ 完成！
```

---

## ✨ 主要功能

✅ **上傳PDF** - 拖放或點擊上傳  
✅ **預覽頁面** - 自動轉換為圖檔縮圖  
✅ **分類頁面** - 按供應商選擇特定頁面  
✅ **壓縮輸出** - 一鍵下載ZIP檔案  

詳見: `功能演示.txt`

---

## 🎯 第一次使用建議

1. **安裝** → 執行 `setup.bat` 或 `setup.sh`
2. **閱讀** → 快速瀏覽 `QUICKSTART.md`
3. **測試** → 用提供的 `供應商PDF圖檔.pdf` 測試
4. **體驗** → 嘗試上傳→分類→下載的完整流程
5. **自訂** → 修改 `config.py` 中的供應商列表

---

## 🔧 常見問題速查

**Q: 點擊setup.bat沒反應？**
A: 
- 確保已安裝Python 3.8+
- 檢查`python --version`
- 手動運行: `pip install -r requirements.txt`

**Q: 運行app.py出現poppler錯誤？**
A:
- Windows: `choco install poppler`
- Mac: `brew install poppler`
- Linux: `sudo apt-get install poppler-utils`

**Q: 其他問題？**
A: 見 `README.md` 的「疑難排解」章節

---

## 📖 學習路徑

```
初級 (5分鐘)
  └─ QUICKSTART.md + 功能演示.txt
     ↓
中級 (15分鐘)
  └─ README.md 完整閱讀
     ↓
進階 (30分鐘)
  └─ ARCHITECTURE.md + 修改代碼
```

---

## 💡 提示

- 💾 **自動保存** - 瀏覽器會記住你的選擇 (刷新不消失)
- 🔄 **重設功能** - 不滿意可點「重設」重新開始
- ➕ **多供應商** - 支援同時分類多個供應商
- 📋 **支援單頁多供應商** - 一頁可分配給多個供應商
- 🗑️ **自動清理** - 臨時檔案自動刪除，無需手動清理

---

## 🌟 下一步

### 短期
- ✅ 使用預設供應商清單測試功能
- ✅ 上傳自己的PDF試試

### 中期
- 📝 修改 `config.py` 中的供應商列表
- 🎨 調整 `templates/index.html` 的UI
- ⚙️ 優化PDF轉圖參數

### 長期
- 🚀 部署到雲端 (Heroku/AWS/Google Cloud)
- 🔐 添加用戶認證
- 💾 集成資料庫儲存元數據

詳見: `README.md` 的「部署到雲端」章節

---

## 📞 需要幫助？

1. **快速問題** → 見本文檔
2. **功能問題** → 見 `功能演示.txt`
3. **技術問題** → 見 `README.md`
4. **架構問題** → 見 `ARCHITECTURE.md`
5. **其他問題** → 見 `QUICKSTART.md` 的常見問題

---

## ✅ 檢查清單

安裝前:
- [ ] Python 3.8+ 已安裝
- [ ] pip 已安裝
- [ ] 系統依賴已安裝 (poppler)

安裝後:
- [ ] setup.sh/setup.bat 執行成功
- [ ] requirements.txt 依賴已安裝
- [ ] 虛擬環境已建立 (可選)

運行前:
- [ ] 瀏覽器已打開
- [ ] 埠口5000未被占用

使用時:
- [ ] PDF成功上傳並顯示預覽
- [ ] 能夠選擇供應商和頁面
- [ ] 能夠下載壓縮檔

---

**准備好了嗎？** 

▶️ 立即按照以下步驟開始:

**Windows:** 雙擊 `setup.bat` 然後 `python app.py`  
**Mac/Linux:** 運行 `./setup.sh` 然後 `python app.py`

訪問 **http://localhost:5000**

祝你使用愉快！🎉

---

📅 **版本**: 1.0  
📝 **最後更新**: 2026年7月  
📧 **反饋**: 遇到問題? 檢查 README.md 或 QUICKSTART.md

