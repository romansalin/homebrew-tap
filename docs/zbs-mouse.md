# ZBS Mouse

[Packages](../README.md) · English · [Русский](zbs-mouse.ru.md) · [简体中文](zbs-mouse.zh-CN.md)

[ZBS Mouse](https://github.com/romansalin/zbs-mouse) remaps mouse buttons per app on macOS 14 or later. Profiles stay on your Mac.

## Install

**First launch on macOS.** ZBS Mouse 0.4.0 is ad-hoc signed and lacks Apple notarization. Gatekeeper may block it. [Apple explains the warning](https://support.apple.com/en-us/102445). You can also [build from source](https://github.com/romansalin/zbs-mouse/blob/main/docs/README.md#development).

```sh
brew install --cask romansalin/tap/zbs-mouse
```

Open **ZBS Mouse** from Applications. Choose **Mouse profiles…** in the menu bar to test a button before granting access.

On a new installation, ZBS Mouse enables **Open at login** on first launch. You can turn it off in **Settings → General**. Upgrades keep your existing preference.

## Update

Before upgrading, [back up your profiles](https://github.com/romansalin/zbs-mouse/blob/v0.4.0/docs/README.md#edit-the-config-file). Version 0.3.0 cannot read profiles with the zoom presets. If you return to 0.3.0, restore a compatible backup.

Choose **Check for Updates…** in ZBS Mouse, or run this command. The `--greedy` option includes apps with a built-in updater.

```sh
brew update && brew upgrade --cask --greedy romansalin/tap/zbs-mouse
```

## Uninstall

Turn off **Open at login** and quit ZBS Mouse before running this command.

```sh
brew uninstall --cask romansalin/tap/zbs-mouse
```

Revoke the app’s permissions in System Settings. Your profiles remain in `~/.config/zbs-mouse/config.json`.

## Publish a cask update

Use a Mac with Ruby, Homebrew and [GitHub CLI](https://cli.github.com/). Sign in to GitHub CLI with access to the published release. You need write access to this tap to push changes.

1. Test the published universal ZIP from a stable [ZBS Mouse release](https://github.com/romansalin/zbs-mouse/releases).
2. From the root of this tap, run the commands below. Replace the example tag with the tested release tag.

   ```sh
   ruby scripts/update-zbs-mouse.rb v1.2.3
   ruby -c Casks/zbs-mouse.rb
   brew style Casks/zbs-mouse.rb
   ```

3. Stop if a command fails. Review the version, URL and SHA-256 in `Casks/zbs-mouse.rb`.
4. Commit the reviewed cask and push it to `main`. This makes the version available to users of this tap.
5. Test the install command on a Mac without an existing copy. Confirm the version under **About ZBS Mouse**.

The [generator](../scripts/update-zbs-mouse.rb) checks the archive against both the published `SHA256SUMS` and GitHub's asset digest. It rejects drafts, prereleases, downgrades and changed archives for the same version. It only writes the local cask. The [template](../scripts/zbs-mouse.rb.in) contains the installation rules.
