# PDF供應商分類工具

一個功能完整的網頁應用，能夠上傳PDF檔案，按供應商分類特定頁面，並壓縮下載。

## 功能特性

✅ **PDF上傳與預覽** - 拖放或點擊上傳PDF，即時顯示頁面縮圖  
✅ **供應商分類** - 下拉選單選擇供應商，支援多個供應商同時分類  
✅ **靈活選擇** - 每個供應商獨立選擇所需頁面  
✅ **批量壓縮** - 按供應商資料夾結構壓縮輸出，一鍵下載  
✅ **響應式設計** - 美觀的UI，適配各種屏幕  

## 系統需求

- Python 3.8+
- pip（Python套件管理器）
- 系統依賴：
  - Linux/Mac: `poppler-utils`（用於PDF轉圖檔）
  - Windows: 已內置或需要單獨安裝

## 安裝步驟

### 1. 安裝系統依賴

**Windows:**
```bash
# 使用Chocolatey
choco install poppler

# 或手動下載: https://blog.alivate.com.au/poppler-windows/
```

**macOS:**
```bash
brew install poppler
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install poppler-utils
```

### 2. 安裝Python依賴

```bash
# 創建虛擬環境（推薦）
python -m venv venv

# 啟動虛擬環境
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 安裝套件
pip install -r requirements.txt
```

## 快速開始

### 方式1: 直接執行（最簡單）

```bash
python app.py
```

然後打開瀏覽器訪問: **http://localhost:5000**

### 方式2: 使用Gunicorn（生產環境）

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 使用方式

1. **上傳PDF**
   - 點擊上傳區域或拖放PDF檔案
   - 系統自動轉換為圖檔並顯示預覽

2. **分類頁面**
   - 點擊「新增供應商分類」
   - 下拉選單選擇供應商
   - 勾選該供應商需要的頁面

3. **重複分類**
   - 可添加多個供應商
   - 每個供應商獨立選擇頁面
   - 支援單頁多供應商

4. **匯出下載**
   - 點擊「匯出壓縮檔」
   - 自動生成ZIP檔案
   - 結構: `供應商名稱/page_X.jpg`

## 文件結構

```
.
├── app.py                    # Flask後端應用
├── requirements.txt          # Python依賴
├── templates/
│   └── index.html           # 前端頁面
└── README.md                # 本文件
```

## API端點

### POST `/api/upload`
上傳PDF並轉換為圖檔

**請求:**
- `file`: PDF檔案

**回應:**
```json
{
  "success": true,
  "session_id": "filename",
  "total_pages": 4,
  "images": [
    {
      "page": 1,
      "image": "data:image/jpeg;base64,...",
      "path": "/tmp/page_0.jpg"
    }
  ]
}
```

### POST `/api/export`
匯出選中的頁面為壓縮檔

**請求:**
```json
{
  "selections": {
    "供應商A": [1, 2],
    "供應商B": [3, 4]
  },
  "session_id": "filename"
}
```

**回應:** ZIP檔案下載

## 配置選項

在 `app.py` 中修改：

```python
# 最大上傳大小（默認50MB）
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

# PDF轉圖檔的DPI（默認150，越高質量越好但文件越大）
images = convert_from_path(pdf_path, dpi=150)

# 圖檔質量（默認85，0-100）
image.save(img_path, 'JPEG', quality=85)

# 預設供應商列表
SUPPLIERS = [
    "供應商A",
    "供應商B",
    "供應商C",
    "供應商D"
]
```

## 疑難排解

### 「找不到poppler」錯誤
```bash
# Windows需要手動安裝poppler或使用環境變數
# 設置POPPLER_PATH環境變數指向poppler安裝位置

# 或在app.py中指定路徑
from pdf2image import convert_from_path
convert_from_path(pdf_path, dpi=150, poppler_path="C:\\Program Files\\poppler\\Library\\bin")
```

### 上傳大檔案超時
增加Flask超時時間或修改 `MAX_CONTENT_LENGTH`

### 臨時檔案堆積
系統使用系統臨時目錄，建議定期清理：
```bash
# Linux/Mac
rm -rf /tmp/page_*.jpg
rm -rf /tmp/export_*.zip

# Windows
# 使用磁盤清理工具或手動刪除%TEMP%目錄下的檔案
```

## 性能優化建議

1. **CDN加速** - 將靜態檔案部署到CDN
2. **圖檔優化** - 調整DPI和質量參數
3. **非同步處理** - 大檔案可使用Celery進行後台處理
4. **緩存** - 添加Redis緩存已處理的PDF

## 部署到雲端

### Heroku
```bash
# 1. 創建Procfile
echo "web: gunicorn app:app" > Procfile

# 2. 添加buildpack
heroku buildpacks:add --index 1 https://github.com/osantana/heroku-buildpack-poppler

# 3. 部署
git push heroku main
```

### AWS/Google Cloud
需要在容器中安裝poppler-utils，使用Dockerfile部署

## 許可證

MIT

## 支援

如有問題，請提交Issue或聯繫開發者
