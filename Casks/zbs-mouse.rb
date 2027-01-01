cask "zbs-mouse" do
  version "0.4.0"
  sha256 "b4ec3eea737c66f9d0304d4f7a71a9bc2ba2180eabc1a94c174888abe1d2d0ad"

  url "https://github.com/romansalin/zbs-mouse/releases/download/v#{version}/zbs-mouse-universal.zip"
  name "ZBS Mouse"
  desc "Remap mouse buttons and horizontal scrolling to per-app shortcuts"
  homepage "https://github.com/romansalin/zbs-mouse"

  auto_updates true
  depends_on macos: :sonoma

  app "ZBS Mouse.app"

  uninstall quit: "dev.romansalin.zbs-mouse"

  zap trash: "~/Library/Preferences/dev.romansalin.zbs-mouse.plist"
end
