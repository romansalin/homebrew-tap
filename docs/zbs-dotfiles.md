# zbs dotfiles

[Packages](../README.md) · English · [Русский](zbs-dotfiles.ru.md) · [简体中文](zbs-dotfiles.zh-CN.md)

[zbs](https://github.com/romansalin/zbs-dotfiles) sets up Zsh, iTerm2, editors and development tools on an Apple silicon Mac. Install Apple Command Line Tools and Homebrew first.

## Install

If you already use chezmoi, [keep your existing source](https://github.com/romansalin/zbs-dotfiles/blob/main/docs/install.md#test-a-different-copy-of-zbs). Existing zbs users can keep their Git checkout and Zsh function.

```sh
brew install romansalin/tap/zbs-dotfiles
zbs plan --select
zbs setup
```

Homebrew installs the launcher, Python and chezmoi. The optional preview uses the packaged release and discards your choices. Close VS Code before setup.

On first setup, zbs clones the repository into the empty or absent `~/.local/share/chezmoi`, verifies the release commit and creates a local branch. It defaults to stable updates. Review the plan before you confirm. Cancelling leaves the checkout in place. Run `zbs setup` again to continue.

## Update or remove

- Run `zbs update --check`, then `zbs update` to review and update your checkout and settings.
- Run `brew update && brew upgrade romansalin/tap/zbs-dotfiles` to upgrade the launcher and the release for new setups.
- Run `brew uninstall romansalin/tap/zbs-dotfiles` to remove the launcher. Your checkout, Zsh function, settings, installed tools and backups remain. See [backup recovery](https://github.com/romansalin/zbs-dotfiles/blob/main/docs/install.md#restore-a-backup).

## Update the formula

The [workflow](../.github/workflows/zbs-dotfiles.yml) checks the latest stable GitHub release daily. You can also run it from Actions on `main`. It compares the archive commit with the Git tag and pins both the commit and the archive SHA-256. It rejects downgrades and changes to the same version.

A new version must pass the macOS installation and launcher tests before the workflow pushes an update branch. Review the pull request or use the comparison link in the run summary to open one. Automatic PR creation requires **Settings → Actions → General → Allow GitHub Actions to create and approve pull requests**. The workflow uses the repository token and never merges a PR.

For a manual update, run `python3 scripts/update-zbs-dotfiles.py latest` in the tap checkout. Review `git diff -- Formula/zbs-dotfiles.rb` and open a pull request. The PR checks install the candidate and test first setup in a disposable home.
