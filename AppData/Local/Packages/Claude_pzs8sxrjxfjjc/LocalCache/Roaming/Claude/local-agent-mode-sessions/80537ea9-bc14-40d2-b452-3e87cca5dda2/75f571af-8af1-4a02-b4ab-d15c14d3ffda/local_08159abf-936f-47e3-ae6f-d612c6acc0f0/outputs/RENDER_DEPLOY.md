# 🚀 部署到 Render - 完整指南（5分鐘）

## 前置要求

### 1️⃣ 創建 GitHub 帳號（免費）
訪問：https://github.com/signup
- 註冊免費帳號
- 驗證郵箱

### 2️⃣ 創建 Render 帳號（免費）
訪問：https://render.com
- 點「Sign Up」
- 用 GitHub 帳號登入（最快）

---

## 部署步驟（5分鐘）

### 步驟 1️⃣：創建 GitHub Repository

1. 登入 GitHub: https://github.com/
2. 點「**New repository**」
3. 取名：`pdf-supplier-tool`
4. 選「**Public**」（免費）
5. 點「**Create repository**」

---

### 步驟 2️⃣：上傳代碼到 GitHub

在你的 outputs 資料夾 PowerShell 執行：

```bash
git init
git config user.email "你的郵箱@gmail.com"
git config user.name "你的名字"
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/你的GitHub用戶名/pdf-supplier-tool.git
git push -u origin main
```

**注意**：把 `你的GitHub用戶名` 換成實際的用戶名

---

### 步驟 3️⃣：連接 Render

1. 登入 Render: https://dashboard.render.com/
2. 點「**New** +」
3. 選「**Web Service**」
4. 選「**Connect a repository**」
5. 找到 `pdf-supplier-tool`，點「**Connect**」

---

### 步驟 4️⃣：配置部署

填寫以下內容：

| 欄位 | 值 |
|------|-----|
| **Name** | `pdf-supplier-tool` |
| **Environment** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |

其他設定保持預設。

---

### 步驟 5️⃣：部署

點「**Deploy**」

等待 2-3 分鐘，看到綠色「**Live**」就成功了！✅

---

## ✅ 完成！

你的應用現在線上了！

**應用網址：**
```
https://pdf-supplier-tool.onrender.com
```

（網址會在部署完成後顯示）

---

## 🔄 後續更新

修改代碼後：

```bash
git add .
git commit -m "Update"
git push origin main
```

Render 會自動部署新版本。

---

## 📞 常見問題

### Q: 部署失敗？
**A:** 檢查：
- `Procfile` 是否存在
- `requirements.txt` 是否存在
- GitHub repository 名稱是否正確

### Q: 應用很慢？
**A:** Render 免費方案會睡眠。升級到付費方案會快。

### Q: 如何自訂域名？
**A:** 升級到付費方案或購買自訂域名。

### Q: 查看部署日誌？
**A:** 在 Render Dashboard 點應用名稱，左側「**Logs**」。

---

祝部署順利！🚀
