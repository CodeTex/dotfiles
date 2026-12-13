# Home configuration and chezmoi

## Scope and intent

- These instructions cover this user's home configuration and dotfiles repo.
  Follow project-specific instructions when working in unrelated repositories.
- Preserve useful personal settings; chezmoi is not a full provisioning system.
- Prefer native tool configuration, conventional startup files, small changes,
  and straightforward daily use. Do not introduce a shell framework or a
  cross-shell configuration generator.
- Fish is the intended main interactive shell, Zsh remains supported, and Bash
  is a minimal fallback. Do not change the account login shell without approval.
- The private Arch/Omarchy machines are not currently managed by this repo.
  Do not assume their defaults should be replaced or automatically imported.
- Use `$HOME` in shell paths, not literal usernames. Use chezmoi's
  `.chezmoi.homeDir` only when a file format requires a rendered absolute path.

## Chezmoi workflow

- Find the source with `chezmoi source-path`; normally it is
  `~/.local/share/chezmoi`. This file is maintained there and deployed to
  `~/AGENTS.md`. See the source repo's `README.md` for further details.
- Before changes, inspect `chezmoi status` and the source repo's `git status`.
  Review intended diffs without exposing secrets. Preserve unrelated changes.
- Decide which copy is authoritative before syncing:
  - Home edits: `chezmoi re-add <targets>` copies already-managed home files
    into the source. `chezmoi add <target>` starts tracking a new file.
  - Source edits: `chezmoi edit <target>` edits source only;
    `chezmoi edit --apply <target>` also applies it when the editor exits.
  - `chezmoi diff <targets>` previews what applying the source would change.
    `chezmoi apply <targets>` updates home from source, not the reverse.
- The user's preferred publication command is the built-in `chezmoi push`.
  It stages, commits, and pushes ALL source changes; it does NOT run re-add.
  Normal local-edit flow: re-add intended targets, review source Git changes,
  then push only with explicit authorization. Do not recreate a push wrapper.
- Prefer targeted re-add/apply for agent work. A blanket re-add can capture
  unrelated home edits; a blanket apply can overwrite them or run scripts.
- `chezmoi update` pulls/rebases source and applies it. It is not a read-only
  status check; get authorization before pulling or applying remote changes.
- Do not enable `git.autoCommit` or `git.autoPush`, or commit/push/deploy without
  explicit authorization for those actions. Creating/tracking files alone is
  not authorization to publish them.
- Removing a managed file involves both source and destination. Do not assume
  deleting or forgetting its source also deletes the home copy. Use targeted
  operations and verify both; do not recursively remove directories that may
  contain untracked local files.
- Track executables under `~/.local/bin` with chezmoi's executable attribute.
  Keep histories, caches, generated installer files, `.DS_Store`, backups,
  and plaintext credentials out of the repo.

## Current configuration

- Bash: `~/.bash_profile` loads the existing `~/.profile` and `~/.bashrc`.
  `.profile` is currently local/untracked. Bash has basic aliases, without
  automatic prompt or directory-jump integrations.
- Zsh: `~/.zshrc` aggregates `~/.zsh/conf.d/*.zsh`, then optional untracked
  `local.zsh` and `secrets.zsh`. The untracked `~/.zshenv` sources Cargo setup
  and is read by noninteractive Zsh too; keep it minimal and quiet.
- Fish: `~/.config/fish/config.fish` is intentionally minimal. Keep interactive
  setup behind `status is-interactive`. No custom tracked `functions/`,
  chezmoi shortcuts, uv shortcuts, or virtualenv activation helpers.
- All three have `ls`, `ll`, `llm`, `la`, `tree`, `sf` (reload own main config),
  and `vf` (edit it in Vim). No `l` alias; keep native `cd`.
- Fish/Zsh use upstream-supported fzf, Starship, and zoxide integration.
  Fish uses Homebrew's Mise vendor activation; avoid double initialization.
  Treat these tools as installed, not something to silently skip if missing.
- Starship: `~/.config/starship.toml`, its default location.
- Mise: `~/.config/mise/config.toml` currently manages Bun/Node. Python is
  managed exclusively through uv. Respect native Go and rustup/Cargo setup;
  do not add competing version managers or invent runtime path overrides.
- Shared executables: `~/.local/bin/uvup` reports runtime package versions and
  newer releases; it does NOT upgrade packages. `gprune` fetches/prunes remote
  refs and asks before force-deleting gone-upstream local branches; confirmed
  deletion can discard unmerged commits. Never run it as a validation check.
- Vim: `~/.vimrc` and `~/.vim/colors/`. Neovim's `~/.config/nvim/` is currently
  untracked; do not overwrite it or silently start tracking it.
- Git uses one canonical `~/.gitconfig` (a chezmoi template) for aliases and
  preferences. Linux renders the private identity; other systems use local
  chezmoi data. Do not recreate a second `~/.config/git/config`.
- Other managed config includes Ghostty, Zed, OpenCode, Pi settings, and
  `~/Brewfile`. Inspect their existing conventions before changing them.

## Sensitive-data boundary

- Without explicit authorization for the specific inspection, do not read,
  print, copy into reports, or upload secret-bearing files. Examples:
  `~/.zsh/secrets.zsh`, future shell secrets files, private SSH keys,
  `~/.pi/agent/auth.json`, `.env` credential files, `~/.npmrc`, `~/.netrc`,
  `~/.git-credentials`, cloud credentials, and Kubernetes credentials.
- Do not read shell histories (`.zsh_history`, `.bash_history`, Fish history),
  which can contain tokens and private commands. Inspect SSH/public config
  selectively rather than dumping entire credential directories.
- Prefer file existence, permissions, and variable names when investigating
  secret setup. Never dump the process environment or enable shell tracing.
- Do not execute real secret-loading startup files during tests. Use isolated
  home directories or syntax-only checks. Do not put secrets in source diffs,
  test fixtures, command arguments, or backups inside the repository.
- Keep private secret files permission-restricted. Untracked secrets are NOT
  backed up by chezmoi; encrypted backup/secret-manager setup is a separate
  explicit decision. This document is guidance, not access control.

## Validation

- Use relevant Bash/Zsh/Fish syntax and startup checks when available; report
  unavailable runtimes rather than installing dependencies without approval.
- Shared-script tests, from the source repo:
  `python3 -m unittest discover -s tests -v`.
- Run `git diff --check` in source and `chezmoi status` after targeted changes.
  Report remaining drift, untested behavior, and destructive-operation risks.
