class ZbsDotfiles < Formula
  desc "Set up and maintain macOS dotfiles with chezmoi"
  homepage "https://github.com/romansalin/zbs-dotfiles"
  url "https://github.com/romansalin/zbs-dotfiles/archive/refs/tags/v0.5.0.tar.gz"
  sha256 "af1ecec84c8071312b10fdfe6e8790b9e946e62dc50cb992fbcc46fdb8835425"
  license "MIT"

  depends_on "chezmoi"
  depends_on :macos
  depends_on "python"

  def install
    commit = "e346167e1a33f87197e3be1c69e8771127e50990"
    (libexec/"release").install Dir["*", ".??*"]
    cp tap_path.dirname.parent/"scripts/launcher.py", libexec/"release/src/launcher.py"
    (bin/"zbs").write <<~SH
      #!/bin/bash
      export PATH="#{formula_opt_bin("python")}:$PATH"
      exec python3 -E -S -B "#{libexec}/release/src/launcher.py" "#{version}" "#{commit}" "$@"
    SH
  end

  def caveats
    <<~EOS
      Preview with zbs plan --select or start with zbs setup.
      First setup needs Git and an empty or absent ~/.local/share/chezmoi.
      Existing zbs users can keep using their checkout and zbs update.
    EOS
  end

  test do
    assert_equal "zbs #{version}", shell_output("#{bin}/zbs --version").strip
    assert_match "Choose components", shell_output("#{bin}/zbs setup --help")
    refute_path_exists testpath/".local/share/chezmoi"
    (testpath/".local/share/chezmoi/keep").write "existing source"
    assert_match "existing", shell_output("#{bin}/zbs setup 2>&1", 1)
    assert_equal "existing source", (testpath/".local/share/chezmoi/keep").read
  end
end
