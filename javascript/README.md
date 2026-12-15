# @crawlora-org/coingecko — CoinGecko API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted CoinGecko API.
It exposes 21 API endpoints for cryptocurrency markets, exchange details, categories, charts, and trending coins through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-javascript-homepage). It does not run a browser or scrape CoinGecko locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by CoinGecko or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-javascript-pricing)

## Install

```sh
npm install @crawlora-org/coingecko
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { CoinGeckoClient } from "@crawlora-org/coingecko";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CoinGeckoClient({ apiKey });
const result1 = await client.coin({ id: "bitcoin" });
console.log(result1);
const result2 = await client.search({ q: "ethereum", limit: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `CoinGeckoClient`. Operation
methods are available directly in camelCase and through the `coingecko`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-coingecko/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-coingecko/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported CoinGecko API endpoints

This package exposes each route below as a direct method and through the `coingecko` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-coingecko/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
