# Git

- PR／MR 用 merge commit 合併，不 squash。
- 不直接 commit 到 `develop` 或 `main`：在 feature branch 工作，經 PR／MR 合併。
- 改 index 的操作（`git add`、`git mv`、`git commit`）循序執行，不並行；批次搬移用迴圈逐一執行。多個 agent 可以並行改不同的檔案，`git add` 與 `git commit` 由一處循序執行。
- `git mv` 一個有未 stage 修改的檔之後，再 `git add` 新路徑，否則 rename 的 commit 只帶到舊內容。驗收看 commit 的內容（`git show HEAD:<path>`），不看工作區。
- 不移除 worktree，除非使用者明確要求。例外：agent 自己為任務建立、branch 已完全併入目標分支、工作區乾淨的 worktree，任務結束就移除。
- 移除含 submodule 的 worktree：submodule 本身是 linked worktree 時，先用 module 的 gitdir 移除內層。submodule 是在這個 worktree 裡 init 的（git 目錄在 `.git/worktrees/<id>/modules/`）時，不加 `--force` 的 `git worktree remove` 會拒絕；在 worktree 裡確認 `git status --porcelain --ignore-submodules=none` 沒有輸出，且 `git submodule foreach --recursive git log --oneline HEAD --branches --tags --not --remotes` 沒有列出 commit（submodule 通常是 detached HEAD，少了 `HEAD` 會漏掉），再執行 `git worktree remove --force`。它會連 `modules/` 一起刪，不先手動刪。
- 不在 linked worktree 裡執行 `git submodule deinit`：它刪的是所有 worktree 共用的 `.git/config` 裡的 `submodule.<name>.url` 與 `active`，設了 `extensions.worktreeConfig` 也一樣，主 checkout 與其他 worktree 的 submodule 都會變成未初始化。誤刪時在主 checkout 執行 `git submodule init` 還原。
- 移除 worktree 前，確認 shell 的工作目錄不在那個 worktree 裡；在裡面時先用一條單獨的 `cd` 回到外面。Windows 上工作目錄在 worktree 裡時，`git worktree remove` 會登出 worktree，卻留下檔案。
- PR／MR 合併後，已完全併入目標分支的 feature branch（本機與遠端）就刪除。保留 `main`、`develop`、還沒合併的、仍是 open PR／MR 的 head 或 base 的，以及 worktree 正在用的 branch。
- 遇到殘留的 `index.lock`：先確認沒有還在執行的 Git process，再移除 lock 並重試。
