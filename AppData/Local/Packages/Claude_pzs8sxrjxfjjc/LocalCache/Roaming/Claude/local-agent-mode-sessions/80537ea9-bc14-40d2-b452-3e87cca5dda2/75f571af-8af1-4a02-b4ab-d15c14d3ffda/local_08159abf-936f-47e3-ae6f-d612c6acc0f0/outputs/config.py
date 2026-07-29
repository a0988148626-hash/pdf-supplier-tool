"""
配置文件 - 自訂應用設置
"""

# 📋 供應商列表 - 修改此列表以添加/刪除供應商
SUPPLIERS = [
    "供應商A",
    "供應商B", 
    "供應商C",
    "供應商D",
]

# 📊 PDF轉圖檔設置
PDF_CONVERSION = {
    'dpi': 150,           # 解析度 (越高越清晰但文件越大, 推薦100-200)
    'format': 'JPEG',     # 圖檔格式 (JPEG 或 PNG)
    'quality': 85,        # 圖檔質量 (0-100, JPEG專用)
}

# 💾 檔案上傳設置
UPLOAD_SETTINGS = {
    'max_size': 50 * 1024 * 1024,  # 最大上傳大小 (50MB)
    'allowed_extensions': {'pdf'},   # 允許的副檔名
    'temp_cleanup': True,            # 是否自動清理臨時檔案
}

# 🌐 應用設置
APP_SETTINGS = {
    'debug': True,                   # 開發模式
    'port': 5000,                    # 埠口
    'host': '127.0.0.1',            # 主機
    'max_workers': 4,               # 並行處理數
}

# 📝 壓縮檔設置
ZIP_SETTINGS = {
    'compression': 'ZIP_DEFLATED',   # 壓縮方式
    'create_folder_structure': True, # 按供應商創建資料夾
}

# 🎨 UI設置
UI_SETTINGS = {
    'theme': 'default',              # 主題
    'show_page_thumbnails': True,    # 顯示頁面縮圖
    'max_preview_height': 200,       # 預覽高度(像素)
}

# 📌 使用說明
"""
修改供應商列表:
    SUPPLIERS = ["公司A", "公司B", "外包廠商", "第三方"]

提高PDF質量:
    PDF_CONVERSION['dpi'] = 200
    PDF_CONVERSION['quality'] = 95

允許更大的檔案:
    UPLOAD_SETTINGS['max_size'] = 200 * 1024 * 1024  # 200MB

改變埠口:
    APP_SETTINGS['port'] = 8000
"""
