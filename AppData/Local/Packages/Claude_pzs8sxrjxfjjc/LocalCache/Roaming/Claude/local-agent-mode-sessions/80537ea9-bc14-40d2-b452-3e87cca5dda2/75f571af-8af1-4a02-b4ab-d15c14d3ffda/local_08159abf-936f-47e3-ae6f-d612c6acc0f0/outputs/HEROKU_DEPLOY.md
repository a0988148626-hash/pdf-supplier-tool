# 🚀 部署到 Heroku - 完整指南（5分鐘）

## 前置要求

### 1️⃣ 創建免費 Heroku 帳戶
訪問：https://www.heroku.com/
- 點「Sign Up」
- 註冊免費帳戶
- 驗證郵箱

### 2️⃣ 安裝 Heroku CLI
訪問：https://devcenter.heroku.com/articles/heroku-cli
- Windows：下載 installer 安裝
- 安裝完後重啟電腦

### 3️⃣ 安裝 Git
訪問：https://git-scm.com/download/win
- 下載並安裝（一直 Next 即可）

---

## 部署步驟（5分鐘）

### 步驟 1️⃣：登入 Heroku

打開 **PowerShell**，進入你的 outputs 資料夾，執行：

```bash
heroku login
```

會打開瀏覽器，點「Log in」並輸入帳號密碼。

---

### 步驟 2️⃣：初始化 Git

在 PowerShell 中執行：

```bash
git init
git config user.email "你的郵箱@gmail.com"
git config user.name "你的名字"
git add .
git commit -m "Initial commit"
```

---

### 步驟 3️⃣：創建 Heroku 應用

執行：

```bash
heroku create 你的應用名稱
```

**應用名稱要求：**
- 只能用小寫字母、數字、破折號
- 必須唯一（例如：`pdf-classifier-2024`、`supplier-pdf-tool`）

例如：
```bash
heroku create pdf-supplier-tool
```

---

### 步驟 4️⃣：部署應用

執行：

```bash
git push heroku main
```

等待部署完成（會看到很多輸出）。

---

### 步驟 5️⃣：打開應用

部署成功後，執行：

```bash
heroku open
```

瀏覽器會自動打開你的應用！🎉

---

## ✅ 完成！

你的應用現在在線上了！

**應用網址：**
```
https://你的應用名稱.herokuapp.com
```

例如：
```
https://pdf-supplier-tool.herokuapp.com
```

---

## 常見問題

### Q: 部署失敗？
**A:** 確保：
- 所有必要檔案都在資料夾中（Procfile、requirements.txt）
- Git 已初始化 (`git init`)
- Heroku CLI 已安裝

### Q: 應用很慢？
**A:** Heroku 免費方案有限制。升級為付費方案會更快。

### Q: 想要自訂網址？
**A:** 升級到付費方案或購買自訂域名。

### Q: 如何更新應用？
**A:** 修改檔案後執行：
```bash
git add .
git commit -m "Update"
git push heroku main
```

---

## 📞 需要幫助？

- Heroku 文檔：https://devcenter.heroku.com/
- Git 教程：https://git-scm.com/doc

祝部署順利！🚀
