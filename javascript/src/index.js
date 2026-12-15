import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CoinGeckoClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-coingecko-js/0.1.0" });
    this["categories"] = (...args) => this.request("coingecko-categories", ...args);
    this["categoryCoins"] = (...args) => this.request("coingecko-category-coins", ...args);
    this["chains"] = (...args) => this.request("coingecko-chains", ...args);
    this["chain"] = (...args) => this.request("coingecko-chain", ...args);
    this["coin"] = (...args) => this.request("coingecko-coin", ...args);
    this["coinAnalysis"] = (...args) => this.request("coingecko-coin-analysis", ...args);
    this["exchange"] = (...args) => this.request("coingecko-exchange", ...args);
    this["exchanges"] = (...args) => this.request("coingecko-exchanges", ...args);
    this["gainersLosers"] = (...args) => this.request("coingecko-gainers-losers", ...args);
    this["global"] = (...args) => this.request("coingecko-global", ...args);
    this["globalCharts"] = (...args) => this.request("coingecko-global-charts", ...args);
    this["learnArticles"] = (...args) => this.request("coingecko-learn-articles", ...args);
    this["markets"] = (...args) => this.request("coingecko-markets", ...args);
    this["newCoins"] = (...args) => this.request("coingecko-new-coins", ...args);
    this["news"] = (...args) => this.request("coingecko-news", ...args);
    this["nftCategory"] = (...args) => this.request("coingecko-nft-category", ...args);
    this["nfts"] = (...args) => this.request("coingecko-nfts", ...args);
    this["search"] = (...args) => this.request("coingecko-search", ...args);
    this["tokenUnlocks"] = (...args) => this.request("coingecko-token-unlocks", ...args);
    this["treasuries"] = (...args) => this.request("coingecko-treasuries", ...args);
    this["trending"] = (...args) => this.request("coingecko-trending", ...args);
  }
}

export { CoinGeckoClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CoinGeckoClient;
