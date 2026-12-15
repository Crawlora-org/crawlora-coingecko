# CoinGecko clients for Crawlora

Official Crawlora client packages for the hosted CoinGecko API. Access 21 API endpoints covering cryptocurrency markets, exchange details, categories, charts, and trending coins from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape CoinGecko locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by CoinGecko or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/coingecko`](javascript/README.md)
- Python: [`crawlora-coingecko`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-coingecko`](go.mod)
- Ruby: [`crawlora-coingecko`](ruby/README.md)
- Java: [`net.crawlora:crawlora-coingecko:0.1.0`](java/README.md)
- PHP: [`crawlora/coingecko`](php/README.md)
- Rust: [`crawlora-coingecko`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 21 selected public CoinGecko API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
