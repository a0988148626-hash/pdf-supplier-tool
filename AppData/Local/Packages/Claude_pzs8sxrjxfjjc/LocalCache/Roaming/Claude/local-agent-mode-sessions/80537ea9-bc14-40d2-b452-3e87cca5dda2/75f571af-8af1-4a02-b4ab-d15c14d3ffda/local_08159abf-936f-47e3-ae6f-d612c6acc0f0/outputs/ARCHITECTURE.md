# 🏗️ 系統架構文檔

## 應用架構

```
┌─────────────────────────────────────────────┐
│          瀏覽器 (Browser)                   │
│  - 上傳PDF                                  │
│  - 預覽頁面                                  │
│  - 選擇供應商和頁面                         │
│  - 下載ZIP                                  │
└────────────────┬────────────────────────────┘
                 │ HTTP/AJAX
                 ▼
┌─────────────────────────────────────────────┐
│         Flask Web伺服器 (app.py)            │
│  ├─ GET  /              → 服務HTML頁面      │
│  ├─ POST /api/upload    → 上傳和轉換PDF    │
│  └─ POST /api/export    → 匯出ZIP檔案      │
└────────────────┬────────────────────────────┘
                 │
        ┌────────┼────────┐
        ▼        ▼        ▼
    ┌────────┬────────┬─────────┐
    │ PDF    │ 圖檔    │ 壓縮    │
    │ 處理   │ 轉換   │ 工具    │
    │        │        │         │
    │ PyPDF2 │ PIL   │ zipfile │
    │ pdf2im │ numpy │         │
    └────────┴────────┴─────────┘
```

## 數據流

### 1. PDF上傳流程

```
用戶上傳PDF
    ↓
[前端] 驗證檔案類型
    ↓
[前端] FormData提交到 /api/upload
    ↓
[後端] 接收檔案
    ↓
[後端] 保存到臨時目錄
    ↓
[後端] PDF轉換為圖檔序列
    ↓
[後端] 圖檔轉換為 base64
    ↓
[後端] 返回 JSON 響應
    ↓
[前端] 顯示頁面縮圖
    ↓
[前端] 顯示供應商選擇介面
```

### 2. 頁面分類流程

```
用戶選擇供應商和頁面
    ↓
[前端] 收集選擇數據
    ↓
[前端] 更新本地狀態
    ↓
[前端] 實時更新UI
    ↓
「匯出」按鈕可用
```

### 3. 壓縮匯出流程

```
用戶點擊「匯出壓縮檔」
    ↓
[前端] 收集所有選擇
    ↓
[前端] 發送JSON到 /api/export
    ↓
[後端] 建立臨時目錄結構
    ↓
[後端] 為每個供應商建立資料夾
    ↓
[後端] 複製選中的圖檔
    ↓
[後端] 創建ZIP壓縮檔
    ↓
[後端] 設定為下載回應
    ↓
[前端] 觸發檔案下載
    ↓
用戶獲得 ZIP 檔案
```

## 技術棧

### 後端
- **框架**: Flask 2.3
- **PDF處理**: pdf2image + Pillow
- **壓縮**: zipfile (Python標準庫)
- **伺服器**: Werkzeug (開發) 或 Gunicorn (生產)

### 前端
- **標記**: HTML5
- **樣式**: CSS3 (Flexbox/Grid)
- **互動**: Vanilla JavaScript (ES6+)
- **API通信**: Fetch API

### 依賴系統
- **PDF轉圖**: poppler-utils (C/C++)

## 檔案結構

```
project/
├── app.py                 # Flask應用主程序 (200行)
├── config.py              # 配置文件 (參考用)
├── requirements.txt       # Python依賴
├── setup.sh              # Linux/Mac設置腳本
├── setup.bat             # Windows設置腳本
├── templates/
│   └── index.html        # 前端頁面 (400行)
├── 供應商PDF圖檔.pdf     # 範例PDF
├── README.md             # 完整文檔
├── QUICKSTART.md         # 快速開始
├── ARCHITECTURE.md       # 本文件
└── static/               # (可選) 靜態檔案目錄
    ├── css/
    │   └── style.css
    └── js/
        └── app.js
```

## 關鍵模塊說明

### Flask 路由

```python
@app.route('/')                    # 服務主頁
@app.route('/api/upload')          # 上傳API
@app.route('/api/export')          # 匯出API
```

### PDF轉換

```python
from pdf2image import convert_from_path
images = convert_from_path(pdf_path, dpi=150)
# 返回: [PIL.Image, PIL.Image, ...]
```

### 圖檔優化

```python
image.save(img_path, 'JPEG', quality=85)
# 結果: ~50-100KB/頁 (取決於內容)
```

### 壓縮打包

```python
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED):
    zipf.write(source, arcname)
# 結果: 約原大小的 20-30%
```

## 性能特性

| 操作 | 時間 | 資源 |
|------|------|------|
| 4頁PDF轉圖 | 2-3秒 | 100-200MB (臨時) |
| 全部頁面壓縮 | 1秒 | 記憶體中進行 |
| 單頁上傳顯示 | <100ms | 預編碼的base64 |

## 安全考慮

✅ **已實現**
- 檔案類型驗證 (只允許PDF)
- 檔案大小限制 (50MB預設)
- 路徑遍歷防護 (secure_filename)
- 臨時檔案自動清理

⚠️ **生產環境建議**
- 添加認證/授權
- 使用HTTPS
- 實施速率限制
- 記錄操作日誌
- 定期掃瞄臨時檔案
- 使用反向代理 (Nginx)

## 可擴展性

### 短期改進
```python
✨ 支持多語言
✨ 添加PDF批量上傳
✨ 支持更多圖檔格式
✨ 顯示檔案大小統計
```

### 中期改進
```python
✨ 非同步處理 (Celery)
✨ 資料庫儲存元數據
✨ 使用者帳戶系統
✨ 雲端儲存整合 (S3/GCS)
✨ WebSocket 即時進度
```

### 長期演進
```python
✨ 微服務架構
✨ 分佈式處理
✨ AI圖檔分類
✨ 文字提取 (OCR)
✨ 行動應用版本
```

## 部署選項

### 1. 本地開發
```bash
python app.py
```
適合: 個人使用、測試

### 2. 小型伺服器
```bash
gunicorn -w 4 app:app
```
適合: 小團隊、內部使用

### 3. Docker容器
```dockerfile
FROM python:3.9
RUN apt-get install poppler-utils
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["gunicorn", "-w", "4", "app:app"]
```
適合: 容器化部署

### 4. 雲端平台
- Heroku: 簡單快速
- AWS Lambda: 無伺服器
- Google Cloud Run: 容器友善
- Render: 免費方案

## 故障排除

### 記錄日誌
```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
```

### 性能分析
```python
import time
start = time.time()
# ... 操作 ...
print(f"耗時: {time.time() - start:.2f}秒")
```

### 記憶體監控
```bash
# Linux
watch -n 1 'ps aux | grep python'

# Python
import psutil
process = psutil.Process()
print(f"記憶體: {process.memory_info().rss / 1024 / 1024:.2f}MB")
```

## 許可和屬性

- Flask: BSD
- Pillow: HPND
- pdf2image: MIT
- poppler: GPL v2

---

**文檔更新時間**: 2024年7月
**版本**: 1.0
