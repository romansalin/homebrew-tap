cask "zbs-mouse" do
  version "0.2.1"
  sha256 "ee72f013e09200df01ebf50dff12173e1d2402ff1b48e741242b760e05441585"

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
