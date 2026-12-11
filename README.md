# Nexpulse Harness Maintenance

Nexpulse 日常維護用的 workspace。Skill 的內容、resources 與工具在 submodule `vendor/nexpulse-harness`（source）；本 repo 版控 source 的 gitlink、安裝設定、Codex 與 Claude Code 的生成入口，以及 pstack 的 Skill 副本。

## 啟動

需要 Git、PowerShell 7 以上、Python 3.11 以上、uv 0.11.4 以上，以及 source repository 的存取權（source 是 private）。

```powershell
git clone --recurse-submodules https://github.com/HyperNexoraX/nexpulse-harness-maintenance.git
Set-Location nexpulse-harness-maintenance
./scripts/kit.ps1 status --check-index --verify-available
```

已有 clone 時，先執行 `git submodule update --init vendor/nexpulse-harness`。正常結果是 `SYNCED`、`index-current: true`，沒有 differences 或 pending-index。

接著在 repo 根目錄開啟 Codex 或 Claude Code，並在各 Host 信任這個專案。

`scripts/kit.ps1` 先找 `build/runtime/bin/uv.exe`，沒有就用 PATH 上的 uv；版本低於 0.11.4 會停下。uv cache 預設在 `build/uv-cache`，有設定 `UV_CACHE_DIR` 時沿用。`build/` 不進 Git。

## 日常工作

- 從 repo 根目錄開始。Host 透過生成入口讀 source 裡的 Skill Body。
- 改 Skill 要在 source 開 feature branch（建議在 `build/wt/` 下建 source 的 worktree），在 source 開 PR。要先在這裡試用，見「試用 source 的修改」。
- Agent 的規則與試行中的工作約定在 [AGENTS.md](AGENTS.md)。還不開 issue 的缺口記在 [parking lot](docs/parking-lot.md)。
- `personal-rules/` 是 Human 個人的跨專案規範與 Claude 的權限片段，不是這個 repo 的規則。source 的 agent-memory 安裝 script 用 `--personal-rules` 把它裝到使用者層級：頂層的 `*.md` 給四個 Host，`<Host>/*.md` 只給該 Host，`claude/permissions.json` 合併進 Claude 的 `permissions`。目錄裡的每個 `*.md` 都會被裝成規範，所以不放說明檔。
- `personal-rules/claude/lang_reminder.py` 是試行中的 `PostToolBatch` hook：每批工具呼叫後注入一行「寫給使用者的句子用繁體中文」。安裝 script 不處理 hook（它會略過這兩個檔），要手動裝：把 script 複製到 `~/.claude/hooks/`，再把 `lang-reminder.settings.json` 的 `hooks.PostToolBatch` 併進 `~/.claude/settings.json`。移除時拿掉那一段設定即可。成效用 `python -I scripts/lang_drift.py <transcript 目錄> --since <安裝日>` 量。

## 同步 source 版本

1. 確認要採用的完整 source SHA，把 submodule 切到那個 commit：

   ```powershell
   git -C vendor/nexpulse-harness fetch origin
   git -C vendor/nexpulse-harness checkout --detach FULL_SOURCE_SHA
   ```

2. 產生 preview。Human 看過 approval view 並核准後，才 apply 工具回傳的 plan：

   ```powershell
   ./scripts/kit.ps1 preview --revision FULL_SOURCE_SHA
   ./scripts/kit.ps1 apply --plan-id APPROVED_PLAN_ID --approval-fingerprint APPROVAL_FINGERPRINT --approval-statement "HUMAN_APPROVAL_WORDS"
   ```

   `APPROVAL_FINGERPRINT` 是 Human 核准的那份 preview 回傳的 `approval-fingerprint`，`HUMAN_APPROVAL_WORDS` 是 Human 核准時的原話；少了任一項，apply 回 `APPROVAL_REQUIRED`，不寫入。

3. 一起 stage `vendor/nexpulse-harness`、`.nexpulse/kit.json`、`.nexpulse/kit.managed.json`、preview 列出的 changed paths，以及需要調整的 `.gitattributes`。
4. 執行 `./scripts/kit.ps1 status --check-index --verify-available`。回 `SYNCED` 後在 feature branch commit，再開 PR。

Apply 不會代為 fetch、checkout、stage 或 commit。Framework 等其他 consumer 不會跟著改版。

## 試用 source 的修改

在 `vendor/nexpulse-harness` checkout 要試用的 source branch（未 commit 的修改也可以），執行 `./scripts/kit.ps1 preview --trial`，核准後 apply。這時 status 回 `TRIAL`，過不了 `--check-index` 的正式 gate。Source 的 PR 合併後，照上一節採用實際的 merge commit。

## pstack Skill

`.claude/skills/` 與 `.agents/skills/` 裡不是 `nexpulse-*` 的 Skill，是 [pstack](https://github.com/backnotprop/pstack)（`cursor/plugins/pstack` 的 mirror）`skills/` 的原樣副本，兩個目錄的內容相同，kit 不管。目前的版本是 `c1a4e9f5775f9230341c4863b8cbf2be90d668d8`。

- 除了 `setup-pstack`，都只在明確呼叫時執行：Claude Code 看 `disable-model-invocation: true`，用 `/<name>` 呼叫；Codex 看各 Skill 的 `agents/openai.yaml`，用 `$<name>` 呼叫。
- `setup-pstack` 會寫使用者層級的設定（例如 `~/.claude/rules/pstack-models.md`）。
- 不手改副本。換版本時整份換掉，並照 pstack 補回執行權限（`core.filemode` 是 `false` 時，複製進來的檔一律記成 `100644`）：

  ```powershell
  Remove-Item build/pstack -Recurse -Force -ErrorAction SilentlyContinue
  git -c core.autocrlf=false clone https://github.com/backnotprop/pstack.git build/pstack
  git -C build/pstack checkout --detach FULL_PSTACK_SHA
  $executables = git -C build/pstack ls-tree -r HEAD skills | Where-Object { $_ -like '100755 *' } |
      ForEach-Object { ($_ -split "`t")[1] -replace '^skills/', '' }
  foreach ($hostDir in '.claude/skills', '.agents/skills') {
      Get-ChildItem $hostDir -Directory | Where-Object Name -notlike 'nexpulse-*' | Remove-Item -Recurse -Force
      Copy-Item build/pstack/skills/* $hostDir -Recurse
      git add -A $hostDir
      foreach ($file in $executables) { git update-index --chmod=+x "$hostDir/$file" }
  }
  ```

  這段會刪掉兩個目錄裡所有不是 `nexpulse-*` 的目錄，所以兩個目錄只放 nexpulse 與 pstack 的 Skill。接著核對 stage 的內容與權限和 pstack 一致，沒有輸出才算完成：

  ```powershell
  foreach ($name in (Get-ChildItem build/pstack/skills -Directory).Name) {
      $expected = git -C build/pstack rev-parse "HEAD:skills/$name"
      foreach ($hostDir in '.claude/skills', '.agents/skills') {
          if ((git write-tree --prefix="$hostDir/$name/") -ne $expected) { "DIFF $hostDir/$name" }
      }
  }
  ```

  改這一節的版本後，在 feature branch commit，開 PR。

## 恢復已知版本

Maintenance 的每個 commit 都保存當時的 source gitlink、設定、manifest 與生成入口。在新的 checkout 恢復：

```powershell
git clone https://github.com/HyperNexoraX/nexpulse-harness-maintenance.git maintenance-recovery
Set-Location maintenance-recovery
git checkout --detach KNOWN_GOOD_MAINTENANCE_COMMIT
git submodule update --init vendor/nexpulse-harness
./scripts/kit.ps1 status --check-index --verify-available
```

## 疑難排解

Windows 上 Codex sandbox 的 OS account 可能和 repo owner 不同，Git 會拒絕讀取。請 Host 的 approval 流程執行唯讀的 status，不要放寬 `safe.directory` 或 source 的 Git root 檢查。

這個 workspace 建立時（M5）的 source 整合、known-good commit 與恢復證據，見 [M5 驗證報告](docs/M5-VERIFICATION.md)。
