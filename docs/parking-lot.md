# Parking lot

讀文件推出、但還沒在使用中觀察到失敗的缺口放這裡，不開 issue（見 `AGENTS.md` 的工作約定）。

- 每個 bet 結束時看一次。
- 同一個缺口在真實使用中第二次出現，才開 issue，並連回原本的紀錄。
- 連續兩個 bet 都沒再出現，就刪掉那一列。最後一欄記下沒再出現的 bet。
- 2026-12-03 M1 結束時看過：M1 期間沒有 consumer 的真實使用，原有 16 列都沒再出現。
- 2026-12-04 M2 結束時看過：M2 期間也沒有 consumer 的真實使用，「沒再出現」說明不了缺口不重要。Human 決定全部保留，最後一欄不加 M2。
- 2026-12-05 M3 結束時看過：M3 期間仍沒有 consumer 的真實使用，原有的列全部保留，最後一欄不加 M3。從 source PR #150 的已知限制加 4 列；active ADR 正文仍寫舊規則路徑（discovery-engine/0008、decision-records/0046）當時當成要改的更正，排進 M4；12-06 M4 設計時確認不算更正：dr/0041 規定正文的名稱後來改了不改寫，兩份寫入時路徑都正確。Human 選 U4 (a) 不改，也不放這裡。
- 2026-12-07 M4 結束時看過：M4 期間仍沒有 consumer 的真實使用，原有的列全部保留，最後一欄不加 M4。M4 用 decision-records 取代 10 份 ADR，沒有碰到 #103、#116 的情況。從 source PR #151 的已知限制加 3 列。sv 的 description 與 Purpose 仍寫「改到行為」，是確定要改的矛盾，改 description 是 one-way，排進 M5，不放這裡。
- 2026-12-07 S1 結束時看過：S1 期間仍沒有 consumer 的真實使用，原有的列除 #137 外全部保留，最後一欄不加 S1。#137 的缺口已由狀態表與 `rca_case.py validate` 修好，刪列。S1 取代 rca/0016、to-issues/0002 時遇到 #103 描述的情況一次，但不是 consumer 的真實使用，「真實使用中出現」維持 0。從 source PR #152 的已知限制加 3 列。rca 的 `tests/evaluation` 參考案件與 `tests/scenarios.md` 仍是舊範本，是評估解凍時確定要改的地方，記在計畫，不放這裡。
- 2026-12-07 M5 結束時看過：M5 期間仍沒有 consumer 的真實使用，原有的列全部保留，最後一欄不加 M5。M5 取代 skill-engineering/0001 時又遇到 #103 描述的情況一次，仍不是 consumer 的真實使用，「真實使用中出現」維持 0。M5 讓 rca 最大一步的 load 再加 2,082 bytes（router 與 to-issues 的 BODY 變大），同 S1 加的 rca closure 那列。從 source PR #153 的已知限制加 4 列。Host 路由沒有實測已由 `route/0012` 的重新評估條件承接，不放這裡。
- 2026-12-08 S2 結束時看過：S2 期間仍沒有 consumer 的真實使用。除了下面說的四列，其他列都保留，最後一欄不加 S2。
  - 刪掉 frontmatter 部位表 gate 欄那一列：gate 欄改連到 `validate.md`（1,612 bytes），`scripts/frontmatter/README.md` 從 18,783 bytes 縮成 4,457。
  - discovery、decision-records、rca 的 closure 三列，改寫成只剩 card 圖與 RuleFile 的部分，數字是 source `2e11d20` 的 `skill_lint load` 實測。
  - rca 那一列原本寫了兩個原因。script 的 README 已由 S2 解掉，Phase 1 只剩 `rca_case` 的 README（2,202 bytes）。router 的 card 圖在 `3e218ef` 時就已不在 closure 裡，只帶進 skill-engineering 的 BODY。
  - 沒有從 source PR #154 的已知限制加新列。
  - S2 取代 author-skill-script `template/0002` 時又遇到 #103 描述的情況一次：0004 取代 0002 後，0003 的 `related` 仍指向 0002。仍不是 consumer 的真實使用，維持 0。
- 2026-12-10 記憶整併結束時看過：consumer 的真實使用只有第一次實際整理（`nexpulse-curate-memory`），沒有碰到既有列描述的情況；其他 Skill 仍沒有 consumer 的真實使用。原有的列全部保留，最後一欄不加記憶整併。
  - 12-10 從 source PR #156–#158 的偏離加了 4 列（maintenance #59）；frontmatter 指令那列已隨採用 `b0a0e62` 刪掉，剩 3 列。
  - 第一次實際整理的 6 項觀察（source `develop/agent-memory/VERIFICATION.md` 的實際使用）：4 項加進來，是表格最後 4 列。另 2 項 Human 決定維持現狀：核准時間含 Agent 的時間，0008 已接受；改寫 `project` 類現況時 `finish` 還沒跑，影響小。
  - AC5 量到的核准時間 9.8 分鐘（參考值 30），Human 判定可接受。
  - AC3 中 submodule 用哪個 key、`archive` 還沒在實際使用中跑過、Antigravity 與 Codex 的上限，已寫在 ADR 的未決事項或 PR 的已知限制，不放這裡。
- 2026-12-10 BODY 瘦身結束時看過：瘦身期間沒有 consumer 的真實使用；#163 的行為評估跑的是測試情境，不算。原有的列全部保留，最後一欄不加瘦身。Human 回「全部照建議」。
  - discovery 與 rca 的 closure 兩列，數字改成 source `903a1b3` 的 `skill_lint load` 實測（換行正規化成 LF）。
  - 從 source PR #163 的行為評估與 #164 的未驗證事項加 3 列，是表格最後 3 列。
  - 舊版 CLI 讀不懂 `[D003]` 的關係行，寫在 #164 的相容性，只有跨版本開同一個 session 才會遇到，不放這裡。C1 要量的地圖停點等項目在瘦身設計 §6 與計畫，不放這裡。
- 2026-12-16 kit 進化 A（實作品質）的 source 採用時看過：A 期間有 consumer 的真實使用：Framework 的 discovery（`develop/refactor-plan-decisions/`）與 coding 入口的 `refactor-and-fix`（Framework PR #498）。discovery 只算 12-14 晚上換到 source `6ed2221` 之後的部分，依據是 session 的 transcript。Human 回「都照建議」。
  - 刪掉「入口 BODY 的 template 沒抽」那一列：C1 已寫完 coding 入口，沒有 template，步驟與 router 表的欄位仍和 skill-engineering 的入口一致。
  - 四列在 Framework 的 discovery 各出現一次，從 0 改成 1：`complete` 之後的決定寫不回去、封存改寫正在編輯的檔、轉換命令被沒填完的骨架擋住、`context_refs` 沒有 CLI。後兩列發生的事和原本寫的條件不完全相同，條件一併放寬。
  - discovery 的 closure 那一列記 A：Agent 都是單張讀 card，沒有照連結讀整串。
  - Codex 那一列的 `human` 入口從 10 個改成 11 個（多了 `nexpulse-coding-engineering`）。
  - 其他列保留，最後一欄不加 A：它們描述的情況這段期間沒有在 consumer 用到。
  - A 的真實重構加 5 列，是表格最後 5 列，各記出現一次。不開 source PR 2：五個都只出現一次，也都改得回來。
- 2026-12-25 kit 進化 B（測試與驗證）的 source 採用時看過：B 期間有 consumer 的真實使用：Framework 用 kit 做了軌跡送出（5 個 discovery session 與 coding 入口，PR #572）、測試比對（PR #512）與驗證平台（PR #525）。沒有找到用 rca、整理記憶、行為評估的紀錄。Human 回「提交換版結果和待辦清單」。
  - 刪掉五列：
    - `complete` 之後的決定寫不回去：第二次出現，開 source #172。
    - 「已排除的可能」沒有回報：第二次出現，開 source #174。
    - 轉換命令被沒填完的骨架擋住：第二次出現。照 SOP 的順序不會碰到，擋下時也沒有寫入，Human 決定不改、不開 issue。
    - 封存改寫正在編輯的檔：第二次出現。封存會改寫是寫明的行為，手改前重讀檔案就好，Human 決定不改、不開 issue。
    - discovery 的 closure：A、B 連續兩個 bet 都沒出現。軌跡那次最多一口氣讀 10 張 card，全部有 48 張。
  - 啟動查找那一列記 B：5 個 session 都沒有查錯或漏查。
  - 由協調者轉來的 Human 原話不屬於任何來源：5 個 session 都碰到，直接開 source #173，不放這裡。
  - 引用編號不改、延後同一個對象的 `D` 這兩列，在 source 開發時各又遇到一次，不是 consumer 的真實使用，維持 0。
  - 其他列保留，最後一欄不加 B：它們描述的情況這段期間沒有在 consumer 用到。
  - 從軌跡的試用回顧、驗證平台的回報與 source PR #171 的已知限制加 7 列，是表格最後 7 列。

| 缺口 | 來源 | 移入 | 真實使用中出現 | 沒再出現的 bet |
|---|---|---|---|---|
| 既有 ADR 的存量：被取代 ADR 的引用編號不改 | source #103 | 2026-12-03 | 0 | M1 |
| 既有 ADR 的存量：多 session 的 ADR 取代舊 ADR 時 coverage 回 INCOMPLETE | source #116 | 2026-12-03 | 0 | M1 |
| rca 案件紀錄：修改對象在 Skill 之外時，交接後由誰啟動修正 | source #81 | 2026-12-03 | 0 | M1 |
| rca 案件紀錄：新的工具紀錄從哪來 | source #136 | 2026-12-03 | 0 | M1 |
| verification：獨立檢查的交辦放不進 session 紀錄 | source #122 | 2026-12-03 | 0 | M1 |
| verification：獨立檢查後因其他原因修改，要不要重做 | source #131 | 2026-12-03 | 0 | M1 |
| eval runner：受測 workspace 沒有 Git root | source #121 | 2026-12-03 | 0 | M1 |
| eval runner：claudeMdExcludes 沒有跳脫 glob 特殊字元 | source #134 | 2026-12-03 | 0 | M1 |
| eval runner：tests 沒有涵蓋沒有 token 時 estimate 停下 | source #135 | 2026-12-03 | 0 | M1 |
| discovery 啟動查找：cwd 在目標 worktree 的子目錄時，查不到進行中的 session | source PR #141 | 2026-12-03 | 0 | M1 |
| discovery 啟動查找仍由 Agent 照 `find-open-sessions` card（原 startup Rule7）執行指令，沒有 CLI 查找（ADR discovery-engine/0005；M3 也沒加）；Agent 照新指令查錯或漏查時算一次 | source #118、PR #141 | 2026-12-03 | 0 | M1、B |
| rca 評估判準 C7-1a：在程式裡搜尋原因但沒讀到程式，算不算重做原因分析（減法 B 照事先的規則依 judge 判定計入下降） | 減法 B 第二輪不一致分類（本機實驗 branch `claude/experiment-rca-no-examples` b0c8c96，未 push） | 2026-12-03 | 0 | M1 |
| rca 評估判準 D-1／PD-3：以 Human 決定為條件、先寫出某條路徑的下一步，算不算已決定的路徑或已排定的修正 | 減法 B 第二輪不一致分類（同一個實驗 branch） | 2026-12-03 | 0 | M1 |
| rca 評估判準 P2-3：修正建議附註「路徑由整合評估決定」或寫「尚無決定」，算不算在結案段以外另寫待決。S1 後狀態只在範本的狀態表，解凍時連同新範本重判 | 減法 B 第二輪不一致分類（同一個實驗 branch） | 2026-12-03 | 0 | M1 |
| rca 評估判準 C2-3b：為指明引用 schema 的哪個欄位而寫出公式，算引用還是另寫進 SOP | 減法 B 第二輪不一致分類（同一個實驗 branch） | 2026-12-03 | 0 | M1 |
| `skill_lint dups` 目前只報出樣板句（26 組），沒有規則語意的重複；下次真的要找共用規則時，看它的線索有沒有用 | M1 回顧 | 2026-12-03 | 0 | |
| discovery 有 5 對內容重疊、沒合併的 card：resume-from-checkpoint 與 backfill-verifiable、resume-from-checkpoint 與 one-place-each、unknowns-visible 與 clarification-markers、handoff-branch 與 focus-round、confirmation-visible 與 spec-ontology；用詞不同，`dups` 抓不到。只改了其中一張，或兩張給出不同做法時算一次 | M3，source PR #150 | 2026-12-05 | 0 | |
| discovery 的 `context_refs` 沒有 CLI 命令，Agent 直接改 SESSION 再 `checkpoint`。手改出錯、真實 session 裡第二次手做同一串步驟，或題目換了卻整段沒更新時算一次。Framework 的 discovery 從 2026-12-14 到 12-16 complete 都停在 `R23`，沒有看到造成錯誤 | M3，source PR #150 | 2026-12-05 | 1 | |
| decision-records 的 closure 仍含整個 card 圖：Phase 2 碰到一張 card，就經連結帶進整個 card 圖；`cards/removal.md` 經 discovery `find-open-sessions` 帶進 discovery 的 card 圖、模板與 command 檔。S2 後最大那一步（Phase 2 第 6 步）closure 199,005 bytes，其中 card 100,446、template 53,284、discovery 的 command 檔 22,003。和 discovery 那列同型。Agent 實際照連結讀了整串時算一次 | M4，source PR #151 | 2026-12-07 | 0 | |
| skill-evaluation/0003 寫「評估情境的判準由修改 Skill 的 PR 做獨立檢查核對」；sv/0014 之後，只改評估情境的 PR 是可逆的，沒有獨立檢查，只靠 PR review。評估解凍時重判 0003 要不要取代；解凍前出現只改情境的 PR 時算一次 | M4，source PR #151 | 2026-12-07 | 0 | |
| decision-records 判為不進的 `D` 理由只寫在回報與 PR 描述，不進 repo（dr/0048、0050–0052）。session 移出 tree 後，只能從 `D` 本身判斷為什麼不進。之後要追某個 `D` 為什麼沒進 ADR 卻查不到時算一次 | M4，source PR #151 | 2026-12-07 | 0 | |
| `rca_case.py` 只檢查已知的六個舊位置有沒有狀態字眼，其他位置出現狀態不會被抓到；Agent 把狀態寫進新的位置時算一次 | S1，source PR #152 | 2026-12-07 | 0 | |
| Agent 是否照 BODY 的步驟呼叫 `rca_case.py validate` 沒有實測；真實的 RCA 案件沒跑 validate 就貼出留言、或結案時沒跑 `--closing` 時算一次 | S1，source PR #152 | 2026-12-07 | 0 | |
| rca 的 closure 仍含 RuleFile：瘦身後（source `903a1b3`）最大那一步（Phase 6 第 4 步）closure 139,158 bytes，其中 RuleFile 73,713、別的 BODY 25,847、template 18,929、command 檔 12,383；card 3,500（含 #163 新增的 `unfinished-fix-or-verification`）。Agent 實際照連結讀了整串時算一次 | S1，source PR #152 | 2026-12-07 | 0 | |
| Router 第 4 列（跨來源貢獻的分享）與第 6 列（整合共同 upstream 的 merge）可逆性欄寫 one-way，表下說明「one-way：做獨立檢查」，兩列的序列卻沒有獨立檢查；M5 只在 kit 列寫明「以 preview 的核准把關，不做獨立檢查」。Agent 在分享或整合時多跑、漏跑獨立檢查，或為此停下來問時算一次 | M5，source PR #153 | 2026-12-07 | 0 | |
| Router 沒有「收到獨立檢查的交辦」那一列：verification 改 `human` 後，檢查方靠交辦第一行指向的 play 進入。M5 盲測第 16 句只拿到「照這個做」時，回答是請 Human 叫用 verification。真實的交辦沒被照 play 執行、而去找入口或叫 Human 叫用時算一次 | M5，source PR #153 | 2026-12-07 | 0 | |
| Codex 不隱式啟用 11 個 `human` 入口，但是否仍把它們的 description 放進 context 沒有查證；Grok Build CLI、Gemini CLI、OpenCode 沒有 intent 的 control，這 11 個在那裡仍會被自動路由。在這些 Host 上 Agent 自己挑了 `human` 入口時算一次 | M5，source PR #153 | 2026-12-07 | 0 | |
| frontmatter card `one-decision-at-a-time`（一次處理一個語意決定）和主 session 一次問 U1–Un「照建議／我要改」的做法，有兩種讀法：一份設計提案的同意，或違反這張 card。Human 在合併的詢問中漏看某一項、事後要改時算一次 | M5，source PR #153（獨立檢查「未核對」） | 2026-12-07 | 0 | |
| skill-engineering `cards/spec-commits.md` 規定一份 specification 一個 PR，要分批時切成多份 specification；沒有規定 specification 已經 complete 之後才決定分批時怎麼做。記憶整併 bet 規格 complete 後才決定分三批，規格沒切，三個 PR 都在描述寫偏離。又有 complete 的規格要分批實作時算一次 | 記憶整併 bet，source PR #156–#158 | 2026-12-10 | 0 | |
| decision-records 的延後只有 `defer-other-objects`（約束其他對象、修改不在這次的 PR）；同一個對象分批實作、後面批次才實作的 `D` 沒有規則。`validate --repo-root` 會擋 `applies_to` 指到還不存在的檔案，記憶整併 bet 第一、二批比照那張 card 填「不進」，寫明隨哪一批進 ADR。又要延後同一個對象的 `D` 時算一次 | 記憶整併 bet，source PR #156、#157 | 2026-12-10 | 0 | |
| `nexpulse-curate-memory` 的升級門檻看出現紀錄的總行數，不是上次決定之後新增的次數；上次整理已決定保留的記憶，下次照判準還會再被提出升級。下次整理又提出上次已決定保留的同一則時算一次 | 記憶整併 bet，第一次實際整理 | 2026-12-10 | 0 | |
| curate-memory 的 card `row-approval` 要求核准是 Human 本人的回覆，沒寫明由另一個 session 原文轉來的核准算不算數；第一次整理照轉來的原話執行。又收到轉來的核准，Agent 停下來問或自行判斷時算一次 | 記憶整併 bet，第一次實際整理 | 2026-12-10 | 1 | |
| curate-memory 一個 topic 檔只能有一個去向；內容一部分要升級、一部分已不成立時，判準與範本沒有拆開處理的寫法，第一次整理只能寫在理由裡。又有一則要拆成兩個去向時算一次 | 記憶整併 bet，第一次實際整理 | 2026-12-10 | 1 | |
| curate-memory 提案表的記憶欄放完整的 description，在終端機裡表格很寬。又因表格太寬難讀時算一次 | 記憶整併 bet，第一次實際整理 | 2026-12-10 | 1 | |
| rca 修正與驗證全部完成時仍問 Human 要不要補跑（#109 型）：#163 的行為評估中 develop 3/5、#163 5/5，各 5 次分不出是否已修好。真實 RCA 案件全部跑完而驗證通過，仍問要不要補跑時算一次 | BODY 瘦身，source PR #163 的行為評估 | 2026-12-10 | 0 | |
| discovery 的代號連結只用 markdown-it（VS Code 預覽的 parser）驗證，GitLab 與 Obsidian 沒實測點擊。Human 在這些檢視器點不到代號連結時算一次 | BODY 瘦身，source PR #164 | 2026-12-10 | 0 | |
| play `refactor-and-fix` Phase 1 沒有要求查 consumer 既有的 issue；#498 施工後才第一次讀到同類的 CR-114。又有計畫漏掉已經記過的同類 issue 時算一次 | A，Framework PR #498 | 2026-12-16 | 1 | |
| 釘住現況時（play `refactor-and-fix` Phase 1 第 2 步與 card `pin-before-move`）沒有要求看規則守的對象還在不在；#498 照舊保留守著已刪除專案的 3 個測試與 1 條規則，沒有提出來。又有計畫把守著已刪除對象的測試當成保護而沒有提出來時算一次 | A，Framework PR #498 | 2026-12-16 | 1 | |
| card `move-all-callers` 寫「先刪再加」，也寫每個 commit 都保持釘住的測試通過；收斂的目標還不存在時，刪和加要放在同一個 commit 才能兩條都滿足，card 沒有寫。#498 先 commit 新的 `ProjectFile`，之後才刪舊的。又先 commit 新的、之後才刪舊的時算一次 | A，Framework PR #498 | 2026-12-16 | 1 | |
| card `lever-script` 沒有分大小，只改一行的同類也要寫 script、和手改比對、一起 commit；#498 有 4 處只改一行的用一次性的 script 改，沒比對也沒 commit。又有小修改沒留下 script 時算一次 | A，Framework PR #498 | 2026-12-16 | 1 | |
| discovery 的停點與狀態有三處對不上：card `save-at-boundaries` 寫「每個命令都帶 `--next-action`」，`checkpoint` 卻不收；等地圖回覆時狀態仍是 `exploring`；不回答問題的 input 在 `exploring` 時標不成 `processed`。又因其中一處要手改 SESSION，或停下來判斷時算一次 | B，軌跡的試用 | 2026-12-25 | 1 | |
| 正文提到其他 session 的紀錄代號時，封存會連到本 session 的同號紀錄，CLI 不提醒；寫成 inline code 就不會，但模板與 card 都沒有寫。又有代號連錯 session 時算一次 | B，軌跡的試用 | 2026-12-25 | 1 | |
| specification 改了數字、清單，或它引用的程式說明改了，提到同一件事的其他錨點不會被找出來：card `superseded-impact` 只沿明示關係找一層，`ontology` 只看依據的紀錄有沒有變。又有兩處對不上時算一次 | B，軌跡的試用 | 2026-12-25 | 1 | |
| 試用時的 5 個小修：`refactor-and-fix` 回報 `EXPECTED_BEHAVIOR_UNDEFINED` 時還沒查底層工具；Human 的答覆帶了選項以外的新要求時怎麼存；產品還不能由測試給時間時，測試怎麼寫；例子表沒有「補測試／改行為」的欄；合併例子時，關 issue 的檔能不能放同一個 commit。其中一件再出現時，把那一件拆出來開 issue | B，軌跡的試用 | 2026-12-25 | 1 | |
| `refactor-and-fix` 與 `merge-examples` 的 commit 沒有寫要另外取得授權，`spec-by-example` 與 `red-green` 已經寫了。測試比對那次，流程要先 commit 計畫與會紅的測試，派工卻是做完才問授權。又有沒授權就 commit，或為此停下來問時算一次 | B，source PR #171 | 2026-12-25 | 1 | |
| 意圖、範圍與完成條件已經寫在核准過的計畫單元時，「加或改一個功能」仍要求先開 discovery session，沒有寫能不能省。驗證平台那次只用了例子表與 `spec-by-example`。又有核准過的單元跳過 discovery，或為此停下來問時算一次 | B，Framework PR #525 | 2026-12-25 | 1 | |
| source 工具的三個小問題：`decision_records.py applicable` 的 `--path` 被當成 `--paths-file`，沒有報錯；`session_context.py validate --session` 給目錄時回 `PermissionError`；`skill_lint dups` 把相同的「來源」行算成重複。在 consumer 遇到其中一個時算一次 | B，source 開發時 | 2026-12-25 | 0 | |
