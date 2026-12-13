fish_add_path --path "$HOME/.local/bin" "$HOME/.cargo/bin"

if status is-interactive
    set -g fish_greeting

    alias ls 'eza'
    alias ll 'eza --long -a'
    alias llm 'eza --long -a --sort=modified'
    alias la 'eza -a --group-directories-first'
    alias tree 'eza --tree'

    abbr --add sf 'source ~/.config/fish/config.fish'
    abbr --add vf 'vim ~/.config/fish/config.fish'

    fzf --fish | source
    starship init fish | source
    zoxide init fish | source

    # Homebrew supplies mise activation through vendor_conf.d/mise-activate.fish.
end
