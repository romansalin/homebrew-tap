# zbs dotfiles

[软件包](../README.zh-CN.md) · [English](zbs-dotfiles.md) · [Русский](zbs-dotfiles.ru.md) · 简体中文

[zbs](https://github.com/romansalin/zbs-dotfiles) 可在搭载 Apple 芯片的 Mac 上配置 Zsh、iTerm2、编辑器和开发工具。请先安装 Apple 命令行工具和 Homebrew。

## 安装

如果你已在使用 chezmoi，请[保留现有仓库](https://github.com/romansalin/zbs-dotfiles/blob/main/docs/install.md#test-a-different-copy-of-zbs)。如果已经通过 Git 安装了 zbs，可以继续使用原有的仓库和 Zsh 函数。

```sh
brew install romansalin/tap/zbs-dotfiles
zbs plan --select
zbs setup
```

Homebrew 会安装启动器、Python 和 chezmoi。第二条命令用于预览，不保存选择，可以跳过。启动安装向导前请关闭 VS Code。

首次运行安装向导时，zbs 会将仓库克隆到 `~/.local/share/chezmoi`，验证发布版本的提交并创建本地分支。该目录必须为空或不存在。默认使用稳定更新通道。请先查看计划再确认安装。取消后仓库会保留，再次运行 `zbs setup` 即可继续。

## 更新或卸载

- 先运行 `zbs update --check` 检查变更，再运行 `zbs update` 更新本地仓库和设置。
- 运行 `brew update && brew upgrade romansalin/tap/zbs-dotfiles` 更新启动器和新安装使用的版本。
- 运行 `brew uninstall romansalin/tap/zbs-dotfiles` 卸载启动器。原有仓库、Zsh 函数、设置、工具和备份都会保留。请参阅[恢复备份](https://github.com/romansalin/zbs-dotfiles/blob/main/docs/install.md#restore-a-backup)。

## 更新配方

[GitHub Actions](../.github/workflows/zbs-dotfiles.yml) 每天检查稳定版，并在 macOS 上测试新版本。请审核拉取请求，或使用运行摘要中的链接创建拉取请求。详见[维护指南](zbs-dotfiles.md#update-the-formula)。
