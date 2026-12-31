# Roman Salin’s Homebrew tap

[ZBS Mouse](https://github.com/romansalin/zbs-mouse) remaps mouse buttons and horizontal scrolling per app on macOS 14 or later. Profiles stay on your Mac.

## Install ZBS Mouse

The cask is ready to install once `Casks/zbs-mouse.rb` appears in this repository. Until then, use the [ZBS Mouse installation guide](https://github.com/romansalin/zbs-mouse/blob/main/docs/README.md#setup).

With [Homebrew](https://brew.sh/) installed, run the following in Terminal.

```sh
brew install --cask romansalin/tap/zbs-mouse
```

Open **ZBS Mouse** from Applications. Choose **Mouse profiles…** from the menu bar to check your mouse before granting access. macOS still applies Gatekeeper checks to apps installed through Homebrew.

## Update or remove

To update with Homebrew, run `brew update` followed by `brew upgrade --cask --greedy romansalin/tap/zbs-mouse`. The cask declares the built-in updater, so a regular upgrade may skip it.

Before uninstalling, turn off **Open at login** and quit ZBS Mouse. Run `brew uninstall --cask romansalin/tap/zbs-mouse` and revoke the app's permissions in System Settings. Your profiles remain in `~/.config/zbs-mouse/config.json`.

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

The [generator](scripts/update-zbs-mouse.rb) checks the archive against both the published `SHA256SUMS` and GitHub's asset digest. It rejects drafts, prereleases, downgrades and changed archives for the same version. It only writes the local cask. The [template](scripts/zbs-mouse.rb.in) contains the installation rules.
