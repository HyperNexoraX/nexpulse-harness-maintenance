# Nexpulse maintenance workspace

以繁體中文協作；technical terms 與 identifiers 保留原文。

## Owner 與路徑

- 本 repo 擁有 workspace 安裝設定、source gitlink、generated Host projections、workspace 自用 Skills 與 Host 設定。
- `vendor/nexpulse-harness` 是獨立 source Git root；Nexpulse canonical、resources、scripts、tests 與修改／整合理由在 source feature branch 保存。
- 開始 source 工作時按需讀取 `vendor/nexpulse-harness/AGENTS.md` 與選定 Skill 的 authoritative Body。生成器使用選定 source revision 內的 locked script bundle。
- 不手改 managed projections 或 manifest；同步走 `scripts/kit.ps1` 的 status／preview／apply。套用前按 current preview-approval rule 核對 Human approval。
- Source 不恢復自用 Host projections；`i-have-adhd` 是本 workspace 自用內容，不屬 kit manifest，不改其 invocation semantics。

## 協作與驗證

- Feature branch 工作，不直接 commit main／develop。Git index mutations 循序；不 squash、不改寫已共享歷史、不刪除 worktree。
- 跨 source 貢獻使用選定 source 中的 skill-collaboration 流程與 versioned records。共同 upstream merge 需對具體 head／base 的 Human review。
- 正式 kit commit 一起 stage config、manifest、gitlink、managed changed paths 與必要 attributes，取得 `status --check-index --verify-available` 的 SYNCED。
- Actual Host discovery、model adherence、Git／CLI 結果分別報告；生成入口不代表 Host 已實測。
- Source 的 `reports/**` 與 `.inspiration/**` 不預讀、不作 current contract；只有使用者明確指定歷史範圍才讀取。
- Source 的行為評估執行結果（`develop/*/evaluation/runs/`、`evaluation/review/`、`evaluation/samples/`）和 `reports/**` 同一類，不預讀、不搜尋、不作 current contract 或撰寫 Skill 的參考；只有審查該次結果、標註與 `nexpulse-skill-evaluation` 的回歸需要時，才讀取直接相關的檔案。

## 工作約定（試行到第一個 bet 結束）

以下約定在試行期間優先於「優先於」欄列出的 Skill 步驟。第一個 bet 結束時逐條決定：寫進 source 的 Skill、改成 script 或 lint，或拿掉。同一條約定被違反兩次，就改用結構（script、lint、範本）擋住，不再加文字。

| 約定 | 優先於 | 靠什麼執行 |
|---|---|---|
| issue 只收四類：使用中觀察到的失敗、擋住手上工作的問題、不可逆後果的風險（例如核准被繞過、紀錄遺失）、文件互相矛盾。其他缺口寫進 `docs/parking-lot.md` | `nexpulse-to-issues` 為範圍以外的改善起草 issue | Human 核准 issue 時對照 |
| 可逆的改動走輕量路徑：刪 prose、修文件、修 script bug、改範本，一個 PR、一次 review；不開 discovery、不寫 ADR、不做獨立檢查與行為評估 | `nexpulse-skill-engineering` 串接 discovery、ADR、驗證的步驟 | PR review |
| one-way door 走完整流程：交付到 consumer、改 description 或 routing、改名、對外寫入。獨立檢查最多 2 次，之後的發現寫進 PR 的已知限制，不開 issue | `nexpulse-skill-verification` 重跑獨立檢查 | PR review |
| 行為評估只在三個條件都成立時跑：改動針對已觀察到的失敗、預期效果大於雜訊、結果會改變合併決定。不新增情境與校準 | `nexpulse-skill-evaluation` 的觸發條件 | 開跑前的費用核准 |
| 同一個行為的文字修正失敗兩次，就改結構（範本、資料形狀、script），或接受現狀 | — | PR review |
| 同時只進行 1 個改善 bet、1 個小修 PR；source 的 open issue 超過 10 筆時，先關閉或移進 parking lot 才開新的。真實 Skill bet 的 appetite 是 2 週，到期不自動延長 | — | 開新 issue 或 bet 前數一次 |
| 每個 bet 結束時採用 source 一次；擋住 consumer 的修正立即採用 | — | Human |
| 減法 PR 的 `nexpulse/ongoing/` 淨行數不超過 0，PR 描述附 `git diff --numstat` 的合計。可載入份量降到 580 KB 以下時拿掉這條 | — | PR review |
