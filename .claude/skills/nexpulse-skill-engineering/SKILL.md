---
name: nexpulse-skill-engineering
description: >-
  依 router 表協調 Nexpulse Skill 的建立與修改，把要求接到各部位的 author、ADR 的彙整與維護、驗證、行為評估、跨來源協作或 kit 同步。Use when 使用者要建立新 Skill，修改、重構或 polish 既有 Skill 的任一部位（frontmatter、Purpose、SOP、Rules、TemplateFile、script），跨 Skill 抽離共用規則，依 discovery session 已確認的 specification 開發，更正、更新、取代或移出 ADR、查找已移出的決策，做驗證或行為評估，貢獻修改給其他來源或整合共同 upstream，或安裝、同步、檢查 Nexpulse kit。SKIP when 需求、範圍或決策還沒收斂而要先做 discovery，要記 issue、補證據或關閉 issue，要對 issue 做 RCA，或只是執行既有 Skill 的任務。
---

<!-- nexpulse:logical-body=linked entity="vendor/nexpulse-harness/nexpulse/ongoing/skills/nexpulse-skill-engineering/" body="vendor/nexpulse-harness/nexpulse/ongoing/skills/nexpulse-skill-engineering/BODY.md" -->

讀取並完整遵循 `vendor/nexpulse-harness/nexpulse/ongoing/skills/nexpulse-skill-engineering/BODY.md`。該檔是 authoritative logical Body；
不得將本 Host projection 視為第二份 semantics source。

以上路徑以 consumer workspace root 為基準；canonical source root 為 `vendor/nexpulse-harness`。
Body 與支援文件的相對引用以各該 canonical 文件所在目錄解析。
文件中以 repository/project root 示意的 `nexpulse/...` script 路徑以 source root 解析；
script 的 inputs／outputs 依其明示 path contract 傳入，不因切換 cwd 改變 owner。
重新生成本 workspace 的 projections 時，明示 source root 與 consumer target root。
