# chezmoi — personal dotfiles

This repository contains my personal configuration managed with [chezmoi](https://www.chezmoi.io/).  
It stores user-level configuration files and settings that I sync across my machines. No sensitive data is included.

**Currently includes:** Linux (Arch/Fedora) configs  
**Planned:** Windows configs (WSL and native)

## Shell configuration

Fish uses a minimal `~/.config/fish/config.fish`; Zsh keeps its modular
`~/.zshrc` setup. Bash is a minimal fallback, with `~/.bash_profile`
loading the existing login environment and `~/.bashrc`.

All three provide `ls`, `ll`, `llm`, `la`, `tree`, `sf` (reload),
and `vf` (edit in Vim). Fish and Zsh initialize fzf, Starship, and zoxide.
Fish uses Homebrew's native Mise activation; when using an installation
without the vendor snippet, add `mise activate fish | source` inside the
interactive block. Python remains managed by uv. Starship uses its default
`~/.config/starship.toml` path.

Shared executables live in `~/.local/bin`:
- `uvup`: reports locked runtime package versions and newer releases;
  despite its name, it does not upgrade packages.
- `gprune`: fetches/prunes remote references, then asks before force-deleting
  local branches whose upstream disappeared. Unmerged commits can be lost.

Local secrets and installer-generated environment files remain untracked.
New shells see removed functions; an already-running shell can retain them
until restarted. No account login-shell change is required.

Run the shared-script regression checks from this source repository:

```sh
python3 -m unittest discover -s tests -v
```

## Daily Commands

- `chezmoi add <path>` — Start tracking a file or directory
- `chezmoi edit <file>` — Edit a source file (opens `$EDITOR`)
- `chezmoi apply` — Apply changes from source to home directory
- `chezmoi diff` — Show what would change
- `chezmoi status` — Preview what `apply` would do
- `chezmoi update` — Update your chezmoi state
- `chezmoi cd` — Open shell in the chezmoi source directory
- `chezmoi forget <file>` — Stop tracking a file

## Key Concepts

**Templates** — Use `{{ }}` syntax in files for dynamic values (e.g., hostname-specific settings). Variables are defined in `.chezmoidata.yaml`.

**Source vs. Deploy** — chezmoi maintains a *source* directory separate from your home directory. `apply` syncs them.

**Conditional Files** — Use `.chezmoiignore` to skip files based on OS or other patterns.

## Setup

```bash
chezmoi init <repo-url>
chezmoi apply
```

## Documentation

Full command reference and advanced features (hooks, scripts, etc.):  
https://www.chezmoi.io/user-guide/command-overview/
