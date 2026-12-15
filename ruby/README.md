# Crawlora CoinGecko API client for Ruby (`crawlora-coingecko`)

This Ruby gem calls Crawlora's hosted CoinGecko API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering cryptocurrency markets, exchange details, categories, charts, and trending coins; it does not call or scrape CoinGecko directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-pricing)

## Install

```ruby
gem "crawlora-coingecko"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/coingecko"

client = Crawlora::Coingecko::Client.new
result = client.request("coingecko-coin", JSON.parse("{\"id\": \"bitcoin\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 21 API operations.

```ruby
client = Crawlora::Coingecko::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported CoinGecko API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-coingecko/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/coingecko/categories` | `coingecko-categories` | CoinGecko categories |
| `GET` | `/coingecko/category/{slug}/coins` | `coingecko-category-coins` | CoinGecko category coins |
| `GET` | `/coingecko/chains` | `coingecko-chains` | CoinGecko chains |
| `GET` | `/coingecko/chains/{id}` | `coingecko-chain` | CoinGecko chain detail |
| `GET` | `/coingecko/coin/{id}` | `coingecko-coin` | CoinGecko coin profile |
| `GET` | `/coingecko/coin/{id}/analysis` | `coingecko-coin-analysis` | CoinGecko coin chart analysis |
| `GET` | `/coingecko/exchange/{id}` | `coingecko-exchange` | CoinGecko exchange detail |
| `GET` | `/coingecko/exchanges` | `coingecko-exchanges` | CoinGecko exchanges |
| `GET` | `/coingecko/gainers-losers` | `coingecko-gainers-losers` | CoinGecko crypto gainers and losers |
| `GET` | `/coingecko/global` | `coingecko-global` | CoinGecko global market snapshot |
| `GET` | `/coingecko/global/charts` | `coingecko-global-charts` | CoinGecko global chart series |
| `GET` | `/coingecko/learn/articles` | `coingecko-learn-articles` | CoinGecko Learn articles |
| `GET` | `/coingecko/markets` | `coingecko-markets` | CoinGecko markets |
| `GET` | `/coingecko/new-coins` | `coingecko-new-coins` | CoinGecko new cryptocurrencies |
| `GET` | `/coingecko/news` | `coingecko-news` | CoinGecko news cards |
| `GET` | `/coingecko/nft/category/{slug}` | `coingecko-nft-category` | CoinGecko NFT category |
| `GET` | `/coingecko/nfts` | `coingecko-nfts` | CoinGecko NFT collections |
| `GET` | `/coingecko/search` | `coingecko-search` | CoinGecko discovery search |
| `GET` | `/coingecko/token-unlocks` | `coingecko-token-unlocks` | CoinGecko incoming token unlocks |
| `GET` | `/coingecko/treasuries` | `coingecko-treasuries` | CoinGecko crypto treasuries |
| `GET` | `/coingecko/trending` | `coingecko-trending` | CoinGecko trending highlights |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-coingecko) for account setup, the API operation reference, and release history.
