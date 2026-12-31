# frozen_string_literal: true

require "digest"
require "fileutils"
require "json"
require "open3"
require "tmpdir"

repo = "romansalin/zbs-mouse"
zip = "zbs-mouse-universal.zip"
tag = ARGV.first
abort "Usage: ruby scripts/update-zbs-mouse.rb vMAJOR.MINOR.PATCH" unless
  ARGV.size == 1 && tag.match?(/\Av\d+\.\d+\.\d+\z/)

metadata, status = Open3.capture2("gh", "release", "view", tag, "--repo", repo,
                                 "--json", "tagName,isDraft,isPrerelease,assets")
abort "Cannot read #{repo} release #{tag}" unless status.success?

release = JSON.parse(metadata)
abort "Expected a published stable release for #{tag}" unless
  release.fetch("tagName") == tag && !release.fetch("isDraft") && !release.fetch("isPrerelease")

asset = release.fetch("assets").find { |file| file.fetch("name") == zip }
abort "Release has no #{zip}" unless asset

sha = Dir.mktmpdir do |dir|
  abort "Download failed" unless system("gh", "release", "download", tag, "--repo", repo, "--dir", dir,
                                        "--pattern", zip, "--pattern", "SHA256SUMS")
  digest = Digest::SHA256.file(File.join(dir, zip)).hexdigest
  checksums = File.readlines(File.join(dir, "SHA256SUMS"), chomp: true)
  abort "ZIP differs from SHA256SUMS" unless checksums.include?("#{digest}  #{zip}")
  abort "ZIP differs from the GitHub release asset" unless asset.fetch("digest") == "sha256:#{digest}"
  digest
end

version = tag.delete_prefix("v")
path = File.expand_path("../Casks/zbs-mouse.rb", __dir__)
if File.exist?(path)
  current = File.read(path)
  previous = current[/^  version "([0-9.]+)"$/, 1]
  abort "Cannot read the current version" unless previous
  abort "Refusing to downgrade #{previous}" if Gem::Version.new(version) < Gem::Version.new(previous)
  abort "Published ZIP changed for #{tag}" if version == previous && !current.include?(%Q(sha256 "#{sha}"))
end

template = File.read(File.join(__dir__, "zbs-mouse.rb.in"))
FileUtils.mkdir_p(File.dirname(path))
File.write(path, template.sub("@VERSION@", version).sub("@SHA256@", sha))
puts "Verified #{tag}. Review Casks/zbs-mouse.rb before committing."
