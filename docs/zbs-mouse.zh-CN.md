# ZBS Mouse

[所有软件包](../README.zh-CN.md) · [English](zbs-mouse.md) · [Русский](zbs-mouse.ru.md) · 简体中文

[ZBS Mouse](https://github.com/romansalin/zbs-mouse/blob/main/README.zh-CN.md) 支持在 macOS 14 及以上版本中为不同应用单独设置鼠标按键。配置保存在你的 Mac 上。

## 安装

**首次在 Mac 上打开时请注意**，ZBS Mouse 0.3.0 采用临时签名，未经 Apple 公证。Gatekeeper 可能会阻止启动。[查看 Apple 的说明](https://support.apple.com/zh-cn/102445)。 你也可以[从源码构建](https://github.com/romansalin/zbs-mouse/blob/main/docs/README.zh-CN.md#开发)。

```sh
brew install --cask romansalin/tap/zbs-mouse
```

从“应用程序”文件夹打开 ZBS Mouse。在菜单栏中选择**鼠标配置…**，即可在授权前测试按键。

全新安装后，首次启动时会默认开启**登录时打开**。可在**设置 → 通用**中关闭。升级会保留原有设置。

## 更新

如果打算退回 0.2.1 版，请先[备份配置文件](https://github.com/romansalin/zbs-mouse/blob/v0.3.0/docs/README.zh-CN.md#编辑配置文件)。旧版无法读取包含自定义按键名称或第 6 至第 32 号按键数据的配置文件。

在 ZBS Mouse 中选择**检查更新…**，或运行以下命令。`--greedy` 选项会将内置更新功能的应用纳入检查范围。

```sh
brew update && brew upgrade --cask --greedy romansalin/tap/zbs-mouse
```

## 卸载

关闭**登录时打开**并退出 ZBS Mouse，然后运行以下命令。

```sh
brew uninstall --cask romansalin/tap/zbs-mouse
```

在“系统设置”中撤销授权。配置文件会保留在 `~/.config/zbs-mouse/config.json`。

## 发布更新

在 Mac 上安装 Ruby、Homebrew 和 [GitHub CLI](https://cli.github.com/)。登录 GitHub CLI，确保账号可以访问已发布的版本，并有此 tap 的写入权限。

1. 测试 [ZBS Mouse 稳定版](https://github.com/romansalin/zbs-mouse/releases)的通用 ZIP 文件。
2. 在 tap 根目录中依次运行以下命令。将示例标签替换为已测试的版本标签。

   ```sh
   ruby scripts/update-zbs-mouse.rb v1.2.3
   ruby -c Casks/zbs-mouse.rb
   brew style Casks/zbs-mouse.rb
   ```

3. 如果命令失败，请停止操作。核对 `Casks/zbs-mouse.rb` 中的版本、下载地址和 SHA-256。
4. 提交已检查的 cask 并推送到 `main`。
5. 在没有安装 ZBS Mouse 的 Mac 上测试安装命令。在**关于 ZBS Mouse**中核对版本。

[脚本](../scripts/update-zbs-mouse.rb)会对照 `SHA256SUMS` 和 GitHub 提供的校验值验证压缩包。它会拒绝草稿、预发布版本、降级和同一版本中被替换的压缩包。脚本仅使用[模板](../scripts/zbs-mouse.rb.in)生成本地 cask。
