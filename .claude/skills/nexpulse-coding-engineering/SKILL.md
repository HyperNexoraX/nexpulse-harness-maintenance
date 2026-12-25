---
name: nexpulse-coding-engineering
description: >-
  把加或改一個功能從例子帶到會失敗的驗收測試，照確認過的測試做到綠，驗收後合併例子；重構與修 bug 先交一份含根因、同類與底層工具的計畫，Human 確認後才改。Use when 使用者要加或改功能且能舉例，要把確認過的紅燈測試做到綠，要重構或修 bug，或實作已驗收要合併例子。SKIP when 主要需求是文件、對 issue 做 RCA，或改善寫不出可觀察的例子也不是重構。
disable-model-invocation: true
---

<!-- nexpulse:logical-body=linked entity="vendor/nexpulse-harness/nexpulse/skills/nexpulse-coding-engineering/" body="vendor/nexpulse-harness/nexpulse/skills/nexpulse-coding-engineering/BODY.md" -->

讀取並完整遵循 `vendor/nexpulse-harness/nexpulse/skills/nexpulse-coding-engineering/BODY.md`。該檔是 authoritative logical Body；
不得將本 Host projection 視為第二份 semantics source。

以上路徑以 consumer workspace root 為基準；canonical source root 為 `vendor/nexpulse-harness`。
Body 與支援文件的相對引用以各該 canonical 文件所在目錄解析。
文件中以 repository/project root 示意的 `nexpulse/...` script 路徑以 source root 解析；
script 的 inputs／outputs 依其明示 path contract 傳入，不因切換 cwd 改變 owner。
重新生成本 workspace 的 projections 時，明示 source root 與 consumer target root。
