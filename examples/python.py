import os

from crawlora_coingecko import CoinGeckoClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CoinGeckoClient(api_key=api_key) as client:
    coin = client.coin(id='bitcoin')
    print('coin', coin)
    search = client.search(q='ethereum', limit=3)
    print('search', search)
