import { CoinGeckoClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CoinGeckoClient({ apiKey });

  const coin = await client.coin({ id: "bitcoin" });
  console.log("coin", coin);
  const search = await client.search({ q: "ethereum", limit: 3 });
  console.log("search", search);
