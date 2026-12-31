cask "zbs-mouse" do
  version "0.3.0"
  sha256 "4d86caafa680714e6d817c2e316c996c606275cd269ccf97841e47fb142d97c3"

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
