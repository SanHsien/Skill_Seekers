# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。
> 現況段的數字是 2026-10-29 依 `main` `a79d768bb127` 查的快照，開工前先重查 GitHub。

## 現況
本 fork 將文件、程式庫與 PDF 轉為技能及知識庫，維持 Windows 的本線差異，Python 最低版本跟隨上游（[FORK](../../FORK.md)、[裁決](../DECISIONS.md)）。2026-10-29 `gh` 查詢顯示 CI、CodeQL 成功，Code scanning 為 0，仍有 chromadb 告警 4 筆且目前無修補版；風險與重看條件見既有裁決，不能因掃描成功稱為全數安全（2026-10-29 `gh` 查詢；docs/DECISIONS.md「2026-10-28」）。上游預設分支雖為 development（日常協作與 PR 目標），本線維護政策已確認維持追蹤 main（穩定發布線）；development 領先之 3.11.0.dev0 開版 commits 已審查，分支政策與評估依據載於 [上游維護](../UPSTREAM.md)（2026-10-30 審查；tools/upstream_baseline.json）。

## 近期：可以直接動手
| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 評估上游 v3.11.0 之後的 `891edf0`、`7e16dc5`、`9e9223d` | 合計約 8,000 行，把本機介面改成開發工作區並新增搜尋與打包指令，還沒發行；會動到本線加過安全限制的本機伺服器 | 讀完差異；本機伺服器仍只綁 loopback、Host 白名單測試通過；`full-suite-compare` 無新增失敗；水位推進 | Claude Opus | docs/DECISIONS.md「2026-12-26」 |
| 推送 2026-11-22 的 Actions 用量削減後，在 Actions 頁重新啟用並觀察兩週 | GitHub 以用量為由停用本 fork 的 Actions；API 仍顯示 enabled，看不出停用；門檻沒有官方數字 | 維護者在 https://github.com/SanHsien/Skill_Seekers/actions 按 Enable；第一個 push run 只有 `test (windows / py3.10)`、`py3.14` 兩格；之後 14 天每天 `gh run list -R SanHsien/Skill_Seekers -L 5` 都有新 run | 維護者＋Claude Sonnet | docs/DECISIONS.md「2026-11-22：GitHub suspended Actions on this fork」 |

## 中期：等條件成立再做
| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 統一上游 anthropic 宣告衝突 | 上游統一版本、`uv.lock` 更新 anthropic，或需要用 `requirements.txt` 安裝完整產品 | 對擬採 SDK 跑真實 SDK 的 enhancement／agent-client 回歸、Python 3.10 解析與 `dev_check`；確認 `pip install -r requirements.txt -e .` 可共同解析才改宣告 | Codex | docs/DECISIONS.md「2026-11-25：certifi 更新與 anthropic 安裝來源衝突」 |
| 修補或重評 chromadb 依賴 | patched version 出現、新版可用，或本專案開始提供 ChromaDB HTTP／改變 HttpClient 暴露面 | 查 `gh api repos/SanHsien/Skill_Seekers/dependabot/alerts?state=open` 的 first_patched_version；最小鎖檔更新後跑 Chroma adapter 測試與 gate，核對告警 state=fixed；無修補時維持已 dismiss（2026-11-08 維護者指示），出現修補版時重開並升級 | Claude Opus | docs/DECISIONS.md「2026-10-28」「2026-11-08」chromadb；src/skill_seekers/cli/adaptors/chroma.py:289、310 |
| 跟隨上游停用 Python 3.10 | 上游提高 `requires-python` 或 CI 矩陣移除 3.10；或 Pillow／filelock 發布支援 3.10 的修補版 | 參考 `7393009` 改 `requires-python`、CI、文件並重新產生鎖檔；`dev_check` 綠，核對 Pillow 與 filelock 的 3.10 分支警示（2026-11-08 的群組與 2026-11-12 的 #489、#490 現皆為 dismissed）已由重掃關閉為 fixed | Claude Opus | docs/DECISIONS.md「2026-11-04（續）」「2026-11-08」「2026-11-12：Pillow 新警示」 |
| 隨選定追蹤線採用上游修正 | 上游合併既有待審 PR，或新增 commit 命中本線功能 | 逐筆核對 MCP null 參數與 provider 行為，Python 最低版本跟隨上游，保留允許路徑與發布 guard；產品回歸相對基準無新增失敗，維護 gate 通過才更新水位 | Codex | docs/DECISIONS.md「2026-10-24」PR／issue 軸；tools/upstream_baseline.json |
| 補查 Windows 路徑邊界與工具顯示候選問題 | 帶標題／程式碼區塊連結或 cp950 主控台觸發問題（磁碟根目錄輸出已於 2026-11-12 修，見 docs/DECISIONS.md） | 先重現才修；工具不因輸出編碼崩潰，連結案例不誤判 | Codex | 深掃報告（2026-10-2x）「未修候選」；docs/DECISIONS.md「2026-10-28」embedding |
| 重評 API 路徑信任範圍 | user_path 放寬，或新增 HTTP 端點直接操作請求中的路徑 | 對新端點測工作區外、允許根目錄、連接點與可信快取案例；重新核對原 CodeQL dismiss 理由，不能沿用舊裁決作自動豁免 | Claude Opus | docs/DECISIONS.md「2026-10-25：把本機使用者指定路徑的 API 端點改成真檢查」 |

## 刻意不做
| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 覆寫根目錄上游 ROADMAP 或承諾其中所有產品功能 | 根目錄 ROADMAP.md 屬上游產品，本檔才是 fork 待辦來源 | 維護者選定具體需求與驗收範圍 |
| 全面重寫上游 Windows 測試 | 跟隨上游（上游 CI 不測 Windows），見 docs/DECISIONS.md「2026-11-04（續）」；維護 CI 不等於全產品測試成功 | 維護者授權平台測試工程或上游完成相容修正 |
| 把舊 TOML 報告直接當現存缺陷，或為無共同祖先強推 | 現行 config_extractor.py 已含 tomllib fallback；無共同祖先是已知歷史 | 有新的可重現 TOML 問題；歷史變更需另外授權 |

## 維護方式
每週依 [上游維護](../UPSTREAM.md) 與 `tools/upstream_baseline.json` 審選定分支的 commit／PR／issue，先釐清 main 與 development 角色，採用理由只記於 [裁決](../DECISIONS.md)。
每月依賴新鮮度、安全公告即重查；維護變更跑 `pwsh -NoProfile -File tools/dev_check.ps1`，產品改動依 [開發指引](../DEVELOPMENT.md) 補 smoke 與受影響回歸，保留 embedding 路徑解析後複查。
