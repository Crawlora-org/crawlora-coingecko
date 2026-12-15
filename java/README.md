# Crawlora CoinGecko API client for Java

The official Java client for Crawlora's hosted CoinGecko API. It exposes 21 endpoints covering cryptocurrency markets, exchange details, categories, charts, and trending coins. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-coingecko</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-java-console) to get an API key.

```java
import net.crawlora.coingecko.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.coin(Map.ofEntries(Map.entry("id", "bitcoin")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported CoinGecko API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-coingecko/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-coingecko)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=coingecko-java-api-docs)
