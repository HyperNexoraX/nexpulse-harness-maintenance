---
name: nexpulse-curate-memory
description: >-
  把 hub 的記憶逐則照判準提出去向（封存、合併或改寫、升級成規範或 Skill、保留），Human 逐列核准後才封存或改寫，升級接 PR 流程，並記錄這次整理。Use when 開場提醒該整理記憶，使用者要求整理、清理或審查記憶，或一件工作完全結束（PR 都已合併或關閉、discovery 已 complete、使用者說告一段落）而要整理和它有關的記憶。SKIP when 只是照記憶的使用指引寫入或更新一則記憶，或主要需求是修改記憶的使用指引、安裝 script 或 hub 工具本身。
---

<!-- nexpulse:logical-body=linked entity="vendor/nexpulse-harness/nexpulse/skills/nexpulse-curate-memory/" body="vendor/nexpulse-harness/nexpulse/skills/nexpulse-curate-memory/BODY.md" -->

讀取並完整遵循 `vendor/nexpulse-harness/nexpulse/skills/nexpulse-curate-memory/BODY.md`。該檔是 authoritative logical Body；
不得將本 Host projection 視為第二份 semantics source。

以上路徑以 consumer workspace root 為基準；canonical source root 為 `vendor/nexpulse-harness`。
Body 與支援文件的相對引用以各該 canonical 文件所在目錄解析。
文件中以 repository/project root 示意的 `nexpulse/...` script 路徑以 source root 解析；
script 的 inputs／outputs 依其明示 path contract 傳入，不因切換 cwd 改變 owner。
重新生成本 workspace 的 projections 時，明示 source root 與 consumer target root。
