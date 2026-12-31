cask "zbs-mouse" do
  version "0.1.0"
  sha256 "8fb191958f70da8782cd3032289a9f9100f99f6c09c4cf986fb351a8f35bd4f0"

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
