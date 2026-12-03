# Parking lot

讀文件推出、但還沒在使用中觀察到失敗的缺口放這裡，不開 issue（見 `AGENTS.md` 的工作約定）。

- 每個 bet 結束時看一次。
- 同一個缺口在真實使用中第二次出現，才開 issue，並連回原本的紀錄。
- 連續兩個 bet 都沒再出現，就刪掉那一列。

| 缺口 | 來源 | 移入 | 真實使用中出現 |
|---|---|---|---|
| 既有 ADR 的存量：被取代 ADR 的引用編號不改 | source #103 | 2026-12-03 | 0 |
| 既有 ADR 的存量：多 session 的 ADR 取代舊 ADR 時 coverage 回 INCOMPLETE | source #116 | 2026-12-03 | 0 |
| rca 案件紀錄：修改對象在 Skill 之外時，交接後由誰啟動修正 | source #81 | 2026-12-03 | 0 |
| rca 案件紀錄：新的工具紀錄從哪來 | source #136 | 2026-12-03 | 0 |
| rca Phase 4：草稿狀態沒寫 | source #137 | 2026-12-03 | 0 |
| verification：獨立檢查的交辦放不進 session 紀錄 | source #122 | 2026-12-03 | 0 |
| verification：獨立檢查後因其他原因修改，要不要重做 | source #131 | 2026-12-03 | 0 |
| eval runner：受測 workspace 沒有 Git root | source #121 | 2026-12-03 | 0 |
| eval runner：claudeMdExcludes 沒有跳脫 glob 特殊字元 | source #134 | 2026-12-03 | 0 |
| eval runner：tests 沒有涵蓋沒有 token 時 estimate 停下 | source #135 | 2026-12-03 | 0 |
| discovery 啟動查找：cwd 在目標 worktree 的子目錄時，查不到進行中的 session | source PR #141 | 2026-12-03 | 0 |
| discovery 啟動查找仍由 Agent 照 Rule7 執行指令，沒有 CLI 查找（ADR discovery-engine/0005）；Agent 照新指令查錯或漏查時算一次 | source #118、PR #141 | 2026-12-03 | 0 |
