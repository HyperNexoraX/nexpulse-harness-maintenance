# Nexpulse maintenance workspace

以繁體中文協作；technical terms 與 identifiers 保留原文。

## 在哪裡改

- 本 repo 擁有安裝設定（`.nexpulse/`）、source gitlink、生成的 Host 入口與 Host 設定（`.codex/config.toml`）。
- `.claude/skills/` 與 `.agents/skills/` 裡不是 `nexpulse-*` 的 Skill 是 pstack 的原樣副本，不手改；版本與換版步驟見 README「pstack Skill」。
- `vendor/nexpulse-harness` 是獨立的 source Git root。Skill 的內容、resources、scripts、tests 與修改理由，都在 source 的 feature branch 改。
- 開始 source 工作前，讀 `vendor/nexpulse-harness/AGENTS.md` 與要用的 Skill Body。
- Source 的 `reports/**`、`.inspiration/**` 與行為評估的執行結果（`develop/*/evaluation/runs/`、`evaluation/review/`、`evaluation/samples/`）預設不讀、不搜尋；什麼時候可以讀，見 source `AGENTS.md` 的「載入範圍」。從本 repo 根目錄開始的 session 不一定會載入 source 的 `AGENTS.md`，所以這裡列出路徑。

## Kit 同步

- `.claude/skills/nexpulse-*`、`.agents/skills/nexpulse-*` 與 `.nexpulse/` 下的 manifest 都是生成的，不手改。同步只用 `scripts/kit.ps1` 的 status、preview、apply；apply 前要有 Human 對該次 preview 的核准。
- Kit 的輸出是上千行 JSON。導到 `build/` 下的檔案，只取 `status`、`plan-id`、`pending-index`、`differences`。
- 採用 source 版本的 commit，照 README「同步 source 版本」一起 stage，且 `status --check-index --verify-available` 要回 `SYNCED`。

## Git

- 在 feature branch 工作，經 PR／MR 以 merge commit 合併，不 squash。不直接 commit 到 main 或 develop，不改寫已共享的歷史。
- 改 index 的操作（`git add`、`git mv`、`git commit`）循序執行。
- 只移除 agent 自己為任務建立、已併入目標分支、工作區乾淨的 worktree；其他 worktree 要使用者明確要求才移除。
- 對 linked worktree 用 `--git-dir` 下指令時，指向那個 worktree 自己的 gitdir（它的 `.git` 檔，或 `.git/modules/vendor/nexpulse-harness/worktrees/<name>`），不用主 gitdir 配 `--work-tree`，交辦給子任務的指令也一樣；主 gitdir 會拿主 checkout 的 HEAD 與 index 比對，`status` 列出整片假的修改。`worktree`、`branch` 這類 repository 層級的指令用主 gitdir 沒問題。
- 移除裡面有 source worktree 的 maintenance worktree 時，先用 module gitdir 移除內層；它會連 `vendor/nexpulse-harness` 一起刪，`mkdir` 補回這個空目錄後，外層不加 `--force` 就能移除。
- 跨 source 的貢獻與共同 upstream 的整合，照 source `nexpulse-skill-engineering` router 表的「跨來源貢獻」與「整合共同 upstream」兩列。共同 upstream 的 merge，要 Human 對具體的 head 與 base 審查。

## 回報

Host 有沒有載入入口、模型有沒有照做、Git 與 CLI 的結果，三者分開回報。生成了入口不代表 Host 已實測。

## 工作約定

以下約定優先於「優先於」欄列出的 Skill 步驟與規則。2026-12-03 第一個 bet（M1）結束時逐條決定了去留：「去處」欄寫之後寫進哪裡，寫進去後從這張表拿掉；寫「常設」的留在這裡。同一條約定被違反兩次，就改用結構（script、lint、範本）擋住，不再加文字。

| 約定 | 優先於 | 靠什麼執行 | 去處 |
|---|---|---|---|
| Skill 與它的相關文件要一致。發現矛盾時，建議的做法是讓它們回到一致，不把延後或留著矛盾當成推薦；修法優先刪到只剩一處 | — | Human review 時對照 | 常設 |
| 讀文件推出的缺口，包括 kit 自己文件的矛盾，當場修或寫進 `docs/parking-lot.md`，不開 issue | — | Human 核准 issue 時對照 | 常設 |
| 行為評估只在三個條件都成立時跑：改動針對已觀察到的失敗、預期效果大於雜訊、結果會改變合併決定。不新增情境與校準 | `nexpulse-skill-evaluation` 的觸發條件；rca `root-cause-correction.md` Rule5（改到行為必做行為驗證） | 開跑前的費用核准 | 常設（評估凍結期間沒有 Skill 承接） |
| 同時只進行 1 個改善 bet、1 個小修 PR；source 的 open issue 超過 10 筆時，先關閉或移進 parking lot 才開新的。bet 的 appetite 用 Human 的 review 次數計（PR 數與退回次數），用完不自動追加 | — | 開新 issue 或 bet 前數一次 | 常設 |
| bet 結束時一定採用 source；中途採用由 Human 決定；擋住 consumer 的修正立即採用 | — | Human | 常設 |
