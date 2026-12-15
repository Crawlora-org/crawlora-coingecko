"""Typed CoinGecko client for the Crawlora hosted API."""

from .platform import CoinGeckoClient, AsyncCoinGeckoClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CoinGeckoClient
AsyncClient = AsyncCoinGeckoClient
__version__ = '0.1.0'
DISPLAY_NAME = 'CoinGecko'
PLATFORM = 'coingecko'
CONTRACT_REVISION = 'sha256:5828b3d4f65a71a97a941ba450024424ce0a593ac1f8b1bf87212fed49bddf21'

__all__ = [
    "CoinGeckoClient", "AsyncCoinGeckoClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
