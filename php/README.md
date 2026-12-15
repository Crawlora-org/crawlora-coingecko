# Crawlora CoinGecko API client for PHP (`crawlora/coingecko`)

This PHP package calls Crawlora's hosted CoinGecko API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering cryptocurrency markets, exchange details, categories, charts, and trending coins. It does not call or scrape CoinGecko directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-php-pricing)

## Install

```sh
composer require crawlora/coingecko
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Coingecko\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("coingecko-coin", ['id' => 'bitcoin']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 21 API operations.

## Supported CoinGecko API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-coingecko/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-coingecko). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-coingecko/blob/main/docs/usage.md).
