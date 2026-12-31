cask "zbs-mouse" do
  version "0.2.0"
  sha256 "64bb4f64c2d62e8eb4005d4205812119acf239ff7a4f102b5f972509b270f9d5"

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
