<div align="center">

# VocPass Bot

**VocPass 的 Discord 狀態監控與社群管理機器人**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![py-cord](https://img.shields.io/badge/discord-py--cord-5865F2?logo=discord&logoColor=white)](https://pycord.dev/)
[![PocketBase](https://img.shields.io/badge/DB-PocketBase-b8dbe4?logo=pocketbase&logoColor=black)](https://pocketbase.io/)

</div>

---

## 這是什麼

VocPass Bot 是部署在 VocPass 社群 Discord 伺服器上的機器人，直接連線 [VocPass Server](https://github.com/VocPass/server) 使用的 PocketBase 資料庫，讓管理者能在 Discord 上即時查看系統使用狀況，並協助管理特定頻道的發言規則。

## 功能

| 功能 | 說明 |
|------|------|
| `/status` | 僅限管理者使用，回傳系統狀態 Embed：總使用者數、開啟共享課表人數、裝置推播數、餐廳投稿數、When2Meet 活動數，以及 [VocPass/android](https://github.com/VocPass/android) 各版本 Release 的下載次數統計 |
| 頻道發言管制 | 對指定頻道（`channel` 環境變數）發言的使用者自動處以 24 小時禁言／封鎖 |

## 技術棧

- **py-cord** — Discord Bot 框架
- **pocketbase** — 與 VocPass Server 共用的資料庫 client
- **aiohttp** — 呼叫 GitHub API 取得 Release 下載統計
- **python-dotenv** — 讀取環境變數

## 環境變數

於專案根目錄建立 `.env`：

```env
TOKEN=your-discord-bot-token
PB_URL=https://your-pocketbase.example.com/
PB_EMAIL=admin@example.com
PB_PASSWORD=your-password
owner_id=your-discord-user-id
channel=123456789012345678,987654321098765432
```

| 變數 | 說明 |
|------|------|
| `TOKEN` | Discord Bot Token |
| `PB_URL` / `PB_EMAIL` / `PB_PASSWORD` | 與 [VocPass Server](https://github.com/VocPass/server) 共用的 PocketBase 連線資訊（需 admin 權限） |
| `owner_id` | 可執行 `/status` 指令的 Discord 使用者 ID |
| `channel` | 停用發言的頻道 ID，多個以逗號分隔 |

## 本機執行

```bash
git clone https://github.com/VocPass/bot.git
cd bot
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# 建立 .env 並填入上方環境變數
python bot.py
```

## 相關專案

| Repo | 說明 |
|------|------|
| [VocPass/server](https://github.com/VocPass/server) | 後端 API 伺服器 |
| [VocPass/ios](https://github.com/VocPass/ios) | iOS / iPadOS / macOS 原生 App |
| [VocPass/android](https://github.com/VocPass/android) | Android App（Flutter） |
