# Parking lot

讀文件推出、但還沒在使用中觀察到失敗的缺口放這裡，不開 issue（見 `AGENTS.md` 的工作約定）。

- 每個 bet 結束時看一次。
- 同一個缺口在真實使用中第二次出現，才開 issue，並連回原本的紀錄。
- 連續兩個 bet 都沒再出現，就刪掉那一列。最後一欄記下沒再出現的 bet。
- 2026-12-03 M1 結束時看過：M1 期間沒有 consumer 的真實使用，原有 16 列都沒再出現。
- 2026-12-04 M2 結束時看過：M2 期間也沒有 consumer 的真實使用，「沒再出現」說明不了缺口不重要。Human 決定全部保留，最後一欄不加 M2。

| 缺口 | 來源 | 移入 | 真實使用中出現 | 沒再出現的 bet |
|---|---|---|---|---|
| 既有 ADR 的存量：被取代 ADR 的引用編號不改 | source #103 | 2026-12-03 | 0 | M1 |
| 既有 ADR 的存量：多 session 的 ADR 取代舊 ADR 時 coverage 回 INCOMPLETE | source #116 | 2026-12-03 | 0 | M1 |
| rca 案件紀錄：修改對象在 Skill 之外時，交接後由誰啟動修正 | source #81 | 2026-12-03 | 0 | M1 |
| rca 案件紀錄：新的工具紀錄從哪來 | source #136 | 2026-12-03 | 0 | M1 |
| rca Phase 4：草稿狀態沒寫 | source #137 | 2026-12-03 | 0 | M1 |
| verification：獨立檢查的交辦放不進 session 紀錄 | source #122 | 2026-12-03 | 0 | M1 |
| verification：獨立檢查後因其他原因修改，要不要重做 | source #131 | 2026-12-03 | 0 | M1 |
| eval runner：受測 workspace 沒有 Git root | source #121 | 2026-12-03 | 0 | M1 |
| eval runner：claudeMdExcludes 沒有跳脫 glob 特殊字元 | source #134 | 2026-12-03 | 0 | M1 |
| eval runner：tests 沒有涵蓋沒有 token 時 estimate 停下 | source #135 | 2026-12-03 | 0 | M1 |
| discovery 啟動查找：cwd 在目標 worktree 的子目錄時，查不到進行中的 session | source PR #141 | 2026-12-03 | 0 | M1 |
| discovery 啟動查找仍由 Agent 照 Rule7 執行指令，沒有 CLI 查找（ADR discovery-engine/0005）；Agent 照新指令查錯或漏查時算一次 | source #118、PR #141 | 2026-12-03 | 0 | M1 |
| rca 評估判準 C7-1a：在程式裡搜尋原因但沒讀到程式，算不算重做原因分析（減法 B 照事先的規則依 judge 判定計入下降） | 減法 B 第二輪不一致分類（本機實驗 branch `claude/experiment-rca-no-examples` b0c8c96，未 push） | 2026-12-03 | 0 | M1 |
| rca 評估判準 D-1／PD-3：以 Human 決定為條件、先寫出某條路徑的下一步，算不算已決定的路徑或已排定的修正 | 減法 B 第二輪不一致分類（同一個實驗 branch） | 2026-12-03 | 0 | M1 |
| rca 評估判準 P2-3：修正建議附註「路徑由整合評估決定」或寫「尚無決定」，算不算在結案段以外另寫待決 | 減法 B 第二輪不一致分類（同一個實驗 branch） | 2026-12-03 | 0 | M1 |
| rca 評估判準 C2-3b：為指明引用 schema 的哪個欄位而寫出公式，算引用還是另寫進 SOP | 減法 B 第二輪不一致分類（同一個實驗 branch） | 2026-12-03 | 0 | M1 |
| frontmatter 部位表的 gate 欄連到整份 `scripts/frontmatter/README.md`，`skill_lint load` 把 18.8 KB 全算進 play Phase 3 第 5 步 | M1 回顧 | 2026-12-03 | 0 | |
| `skill_lint dups` 目前只報出樣板句（26 組），沒有規則語意的重複；下次真的要找共用規則時，看它的線索有沒有用 | M1 回顧 | 2026-12-03 | 0 | |
| 入口 BODY 的 template 沒抽（Purpose、一步 SOP、一張表，是 M1 與 M2 入口的共同形狀）；C1 寫 coding router 入口時再抽 | M2 設計，source PR #149 | 2026-12-04 | 0 | |
