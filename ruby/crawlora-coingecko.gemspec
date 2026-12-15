require_relative "lib/crawlora/coingecko/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-coingecko"
  spec.version = Crawlora::Coingecko::VERSION
  spec.summary = "CoinGecko API client for Crawlora (21 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted CoinGecko API. Access cryptocurrency markets, exchange details, categories, charts, and trending coins. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-coingecko", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-coingecko/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
