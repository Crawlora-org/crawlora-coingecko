import { CoinGeckoClient } from "../src/index.js";

const client = new CoinGeckoClient({ apiKey: "test-key" });
void client.categoryCoins({"slug": "sample"});
void client.request("coingecko-category-coins", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("coingecko-category-coins", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("coingecko-category-coins", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.categoryCoins({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("coingecko-category-coins", {"slug": "sample", "page": 1, "limit": 1, "vs_currency": "btc"}, { responseType: "text" });
const rawText: Promise<string> = client.request("coingecko-category-coins", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("coingecko-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.categoryCoins();
