# Fork 維護說明

本 repo fork 自 [`yusufkaraaslan/Skill_Seekers`](https://github.com/yusufkaraaslan/Skill_Seekers)，
沿用 MIT License 與完整 Git 歷史。

## 為什麼維護 fork

- 保留原作者持續更新的 Skill Seekers AI Agent 技能與知識庫轉換層、18 種數據來源輸入、40 個 MCP 工具與多平台打包能力。
- 採 Windows-first 維護：Windows 11 + PowerShell 是主要開發、除錯與完整驗收環境。
- 公開入口維持繁體中文為主，英文鏡像放 [`README.en.md`](README.en.md)。
- 建立可重現的 Windows 開發 gate、Windows CI job，以及逐筆審查的上游追蹤（涵蓋 commit、PR 與 issue 水位）。
- 產品執行路徑以上游為準；本線不發佈第三方套件取代上游官方發布，亦不變更上游授權。

**回貢判準：修的是上游通用 bug 就送回去；這裡獨創的文件與 Windows 維護骨架留在這裡。**
回貢前必須在當次對話取得維護者明確同意；「fork」、「建開發環境」、「開 PR」都不是同意。

## 與上游的差異

| 項目 | 說明 |
|---|---|
| `README.md` | 繁中主檔；加入 fork 維護資訊與快速入口 |
| `README.en.md` | 英文鏡像；加入 fork 維護資訊 |
| `AGENTS.md` | 本 fork 的 AI 維護單一真相源 |
| `NOTICE.md` / `FORK.md` / `LICENSE` | 來源、授權與同步說明 |
| `src/skill_seekers/local_server_security.py`、`cors_config.py`、`embedding/server.py`、`api/main.py` | 本機無驗證伺服器預設只綁 `127.0.0.1`、CORS 預設無來源（`*` 需明寫）、loopback 綁定時加 Host 白名單；見 docs/DECISIONS.md「2026-11-22：本機伺服器預設只綁 loopback」。回貢上游前需維護者同意 |
| `tools/dev_check.ps1` | Windows 本機一鍵 gate（維護工具，不安裝重型依賴） |
| `tools/bootstrap_dev.ps1` | Windows 本機一鍵初始化與驗收（支援 `-All` 參數安裝產品依賴） |
| `tools/test_product.ps1` | Windows 原生產品冒煙測試執行腳本 |
| `requirements-dev.txt` | 維護依賴清單（pytest, ruff） |
| `.github/workflows/ci.yml` | 純 Windows 原生 CI：compile / ruff / 維護測試 / 連結檢查；PR 跑 Python 3.10–3.14 矩陣（必要檢查），push 到 main 只跑 3.10、3.14 |
| `.github/workflows/sentence-transformers-security.yml` | 從 `ci.yml` 拆出的 sentence-transformers 安全回歸，只在 `pyproject.toml`／`uv.lock`／該測試變動時跑 |
| 刪除的上游 workflow | `docker-publish.yml`、`release.yml`、`scheduled-updates.yml`、`vector-db-export.yml`、`test-vector-dbs.yml`、`quality-metrics.yml`：在 fork 被守衛擋下從不執行，卻持續產生 skipped run；GitHub 以用量為由停用本 fork 的 Actions 後刪除，見 docs/DECISIONS.md「2026-11-22：GitHub suspended Actions on this fork」 |
| `.github/workflows/fork-product-tests.yml`、`tools/fork_product_tests.txt` | Windows 產品測試 job：上游 `tests.yml` 被守衛擋在 fork 外，這個 job 補跑 fork 移植／修改過的 `tests/` 離線子集（清單在 `tools/fork_product_tests.txt`） |
| `.github/workflows/full-suite-compare.yml` | 只在推到 `verify/*` 分支時跑：新舊兩版各跑一次完整離線測試，只要出現舊版沒有的失敗就變紅 |
| `tests/conftest.py` 的暫時家目錄 | Windows 的 `Path.home()` 不看 `HOME`，上游測試會把測試技能裝進開發者真正的家目錄 |
| `.github/workflows/upstream-check.yml` | 每週對上游做未審查 commit、PR、issue 水位檢查 |
| `.github/workflows/dependency-freshness.yml` | 每月依賴新鮮度檢查 |
| `.github/workflows/codeql.yml` | CodeQL 安全掃描工作流程（ubuntu；push 只在改到 `.py` 時跑，PR 與每週排程不過濾） |
| `docs/DECISIONS.md`、`docs/UPSTREAM.md`、`docs/DEVELOPMENT.md` | fork 維護與決策文件 |
| `REVIEW.md` | 全庫風險與審查快照 |

核心代碼與 MCP 工具在 `src/`，以上游為準。

## 分支與 remote

- `origin/main`：SanHsien 維護線，也是唯一長期分支。
- `upstream/main`：上游發佈線（本線已採用到 v3.11.0，水位見 `tools/upstream_baseline.json`）。
- `upstream/development`：上游日常開發線。
