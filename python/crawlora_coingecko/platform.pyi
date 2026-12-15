from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelCoingeckoTrendingResponseDoc = TypedDict('ModelCoingeckoTrendingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoTrendingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoTrendingResponse = TypedDict('ModelCoingeckoTrendingResponse', {
    'categories': NotRequired[list[ModelCoingeckoTrendingCategory]],
    'coins': NotRequired[list[ModelCoingeckoTrendingCoin]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoTrendingCoin = TypedDict('ModelCoingeckoTrendingCoin', {
    'change_1h_percent': NotRequired[float],
    'change_24h_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoTrendingCategory = TypedDict('ModelCoingeckoTrendingCategory', {
    'change_1h_percent': NotRequired[float],
    'change_24h_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoTreasuriesResponseDoc = TypedDict('ModelCoingeckoTreasuriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoTreasuriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoTreasuriesResponse = TypedDict('ModelCoingeckoTreasuriesResponse', {
    'asset': NotRequired[str],
    'entities': NotRequired[list[ModelCoingeckoTreasuryEntityRow]],
    'fetched_at': NotRequired[str],
    'holder_type': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoTreasuryEntityRow = TypedDict('ModelCoingeckoTreasuryEntityRow', {
    'activity_30d': NotRequired[str],
    'country': NotRequired[str],
    'entity_type': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'mnav': NotRequired[float],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'ticker': NotRequired[str],
    'today_value_usd': NotRequired[float],
    'top_holdings': NotRequired[str],
    'total_cost_usd': NotRequired[float],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoTokenUnlocksResponseDoc = TypedDict('ModelCoingeckoTokenUnlocksResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoTokenUnlocksResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoTokenUnlocksResponse = TypedDict('ModelCoingeckoTokenUnlocksResponse', {
    'coins': NotRequired[list[ModelCoingeckoTokenUnlockRow]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelCoingeckoTokenUnlockRow = TypedDict('ModelCoingeckoTokenUnlockRow', {
    'change_1h_percent': NotRequired[float],
    'change_24h_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'market_cap': NotRequired[float],
    'name': NotRequired[str],
    'next_unlock_amount': NotRequired[float],
    'next_unlock_percent': NotRequired[float],
    'next_unlock_symbol': NotRequired[str],
    'next_unlock_time_left': NotRequired[str],
    'next_unlock_value_usd': NotRequired[float],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'released_percent': NotRequired[float],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoSearchResponseDoc = TypedDict('ModelCoingeckoSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoSearchResponse = TypedDict('ModelCoingeckoSearchResponse', {
    'asset_platforms': NotRequired[list[ModelCoingeckoSearchAssetPlatform]],
    'categories': NotRequired[list[ModelCoingeckoSearchCategory]],
    'coins': NotRequired[list[ModelCoingeckoSearchCoin]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'markets': NotRequired[list[ModelCoingeckoSearchMarket]],
    'nft_contracts': NotRequired[list[ModelCoingeckoSearchNftcontract]],
    'posts': NotRequired[list[ModelCoingeckoSearchPost]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelCoingeckoSearchPost = TypedDict('ModelCoingeckoSearchPost', {
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoSearchNftcontract = TypedDict('ModelCoingeckoSearchNftcontract', {
    'address': NotRequired[str],
    'asset_platform_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoSearchMarket = TypedDict('ModelCoingeckoSearchMarket', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoSearchCoin = TypedDict('ModelCoingeckoSearchCoin', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'market_cap_rank': NotRequired[int],
    'name': NotRequired[str],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoSearchCategory = TypedDict('ModelCoingeckoSearchCategory', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoSearchAssetPlatform = TypedDict('ModelCoingeckoSearchAssetPlatform', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoNftsResponseDoc = TypedDict('ModelCoingeckoNftsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoNftsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoNftsResponse = TypedDict('ModelCoingeckoNftsResponse', {
    'collections': NotRequired[list[ModelCoingeckoNftcollectionRow]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoNftcollectionRow = TypedDict('ModelCoingeckoNftcollectionRow', {
    'chain': NotRequired[str],
    'change_24h_percent': NotRequired[float],
    'change_30d_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'floor_price_native': NotRequired[float],
    'floor_price_usd': NotRequired[float],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'market_cap_native': NotRequired[float],
    'market_cap_usd': NotRequired[float],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'sales_24h': NotRequired[int],
    'url': NotRequired[str],
    'volume_24h_native': NotRequired[float],
    'volume_24h_usd': NotRequired[float],
}, total=False)

ModelCoingeckoNftCategoryResponseDoc = TypedDict('ModelCoingeckoNftCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoNftcategoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoNftcategoryResponse = TypedDict('ModelCoingeckoNftcategoryResponse', {
    'collections': NotRequired[list[ModelCoingeckoNftcollectionRow]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'name': NotRequired[str],
    'page': NotRequired[int],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoNewsResponseDoc = TypedDict('ModelCoingeckoNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoNewsResponse = TypedDict('ModelCoingeckoNewsResponse', {
    'articles': NotRequired[list[ModelCoingeckoNewsArticle]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelCoingeckoNewsArticle = TypedDict('ModelCoingeckoNewsArticle', {
    'coins': NotRequired[list[ModelCoingeckoNewsCoin]],
    'image_url': NotRequired[str],
    'published_text': NotRequired[str],
    'publisher': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoNewsCoin = TypedDict('ModelCoingeckoNewsCoin', {
    'change_percent': NotRequired[float],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoNewCoinsResponseDoc = TypedDict('ModelCoingeckoNewCoinsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoNewCoinsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoNewCoinsResponse = TypedDict('ModelCoingeckoNewCoinsResponse', {
    'coins': NotRequired[list[ModelCoingeckoNewCoinRow]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoNewCoinRow = TypedDict('ModelCoingeckoNewCoinRow', {
    'chain': NotRequired[str],
    'change_1h_percent': NotRequired[float],
    'change_24h_percent': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'fully_diluted_valuation': NotRequired[float],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'last_added': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
    'volume_24h': NotRequired[float],
}, total=False)

ModelCoingeckoMarketsResponseDoc = TypedDict('ModelCoingeckoMarketsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoMarketsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoMarketsResponse = TypedDict('ModelCoingeckoMarketsResponse', {
    'coins': NotRequired[list[ModelCoingeckoMarketCoin]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoMarketCoin = TypedDict('ModelCoingeckoMarketCoin', {
    'change_1h_percent': NotRequired[float],
    'change_24h_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'market_cap': NotRequired[float],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
    'volume_24h': NotRequired[float],
}, total=False)

ModelCoingeckoLearnArticlesResponseDoc = TypedDict('ModelCoingeckoLearnArticlesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoLearnArticlesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoLearnArticlesResponse = TypedDict('ModelCoingeckoLearnArticlesResponse', {
    'articles': NotRequired[list[ModelCoingeckoLearnArticle]],
    'category': NotRequired[str],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelCoingeckoLearnArticle = TypedDict('ModelCoingeckoLearnArticle', {
    'author': NotRequired[str],
    'category': NotRequired[str],
    'excerpt': NotRequired[str],
    'image_url': NotRequired[str],
    'published_date': NotRequired[str],
    'rating_score': NotRequired[float],
    'rating_text': NotRequired[str],
    'rating_votes': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCoingeckoGlobalChartsResponseDoc = TypedDict('ModelCoingeckoGlobalChartsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoGlobalChartsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoGlobalChartsResponse = TypedDict('ModelCoingeckoGlobalChartsResponse', {
    'fetched_at': NotRequired[str],
    'kind': NotRequired[str],
    'limit': NotRequired[int],
    'range': NotRequired[str],
    'series': NotRequired[list[ModelCoingeckoGlobalChartSeries]],
    'source_url': NotRequired[str],
}, total=False)

ModelCoingeckoGlobalChartSeries = TypedDict('ModelCoingeckoGlobalChartSeries', {
    'name': NotRequired[str],
    'points': NotRequired[list[ModelCoingeckoGlobalChartPoint]],
}, total=False)

ModelCoingeckoGlobalChartPoint = TypedDict('ModelCoingeckoGlobalChartPoint', {
    'datetime': NotRequired[str],
    'timestamp': NotRequired[int],
    'value': NotRequired[float],
}, total=False)

ModelCoingeckoGlobalResponseDoc = TypedDict('ModelCoingeckoGlobalResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoGlobalResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoGlobalResponse = TypedDict('ModelCoingeckoGlobalResponse', {
    'bitcoin_dominance_percent': NotRequired[float],
    'bitcoin_market_cap_usd': NotRequired[float],
    'categories_tracked': NotRequired[int],
    'coins_tracked': NotRequired[int],
    'ethereum_dominance_percent': NotRequired[float],
    'exchanges_tracked': NotRequired[int],
    'fetched_at': NotRequired[str],
    'market_cap_change_1y_percent': NotRequired[float],
    'market_cap_change_24h_percent': NotRequired[float],
    'market_cap_usd': NotRequired[float],
    'source_url': NotRequired[str],
    'stablecoin_market_cap_usd': NotRequired[float],
    'stablecoin_share_percent': NotRequired[float],
}, total=False)

ModelCoingeckoGainersLosersResponseDoc = TypedDict('ModelCoingeckoGainersLosersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoGainersLosersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoGainersLosersResponse = TypedDict('ModelCoingeckoGainersLosersResponse', {
    'fetched_at': NotRequired[str],
    'gainers': NotRequired[list[ModelCoingeckoGainerLoserRow]],
    'limit': NotRequired[int],
    'losers': NotRequired[list[ModelCoingeckoGainerLoserRow]],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoGainerLoserRow = TypedDict('ModelCoingeckoGainerLoserRow', {
    'change_24h_percent': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
    'volume_24h': NotRequired[float],
}, total=False)

ModelCoingeckoExchangesResponseDoc = TypedDict('ModelCoingeckoExchangesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoExchangesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoExchangesResponse = TypedDict('ModelCoingeckoExchangesResponse', {
    'exchanges': NotRequired[list[ModelCoingeckoExchangeRow]],
    'fetched_at': NotRequired[str],
    'kind': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoExchangeRow = TypedDict('ModelCoingeckoExchangeRow', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'kind': NotRequired[str],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'trust_score': NotRequired[float],
    'url': NotRequired[str],
    'volume_24h': NotRequired[float],
    'volume_24h_text': NotRequired[str],
}, total=False)

ModelCoingeckoExchangeDetailResponseDoc = TypedDict('ModelCoingeckoExchangeDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoExchangeDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoExchangeDetailResponse = TypedDict('ModelCoingeckoExchangeDetailResponse', {
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'kind': NotRequired[str],
    'limit': NotRequired[int],
    'markets': NotRequired[list[ModelCoingeckoExchangeMarketRow]],
    'name': NotRequired[str],
    'source_url': NotRequired[str],
    'trust_score': NotRequired[float],
    'volume_24h': NotRequired[float],
    'volume_24h_text': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoExchangeMarketRow = TypedDict('ModelCoingeckoExchangeMarketRow', {
    'coin_id': NotRequired[str],
    'coin_name': NotRequired[str],
    'coin_symbol': NotRequired[str],
    'coin_url': NotRequired[str],
    'depth_minus_2_percent': NotRequired[float],
    'depth_plus_2_percent': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'last_updated': NotRequired[str],
    'pair': NotRequired[str],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'spread_percent': NotRequired[float],
    'volume_24h': NotRequired[float],
    'volume_percent': NotRequired[float],
}, total=False)

ModelCoingeckoAnalysisResponseDoc = TypedDict('ModelCoingeckoAnalysisResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoAnalysisResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoAnalysisResponse = TypedDict('ModelCoingeckoAnalysisResponse', {
    'absolute_change': NotRequired[float],
    'annotations': NotRequired[list[dict[str, Any]]],
    'annotations_point_count': NotRequired[int],
    'annotations_source_url': NotRequired[str],
    'fetched_at': NotRequired[str],
    'first_price': NotRequired[float],
    'high_low_range_percent': NotRequired[float],
    'id': NotRequired[str],
    'last_price': NotRequired[float],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'percent_change': NotRequired[float],
    'points': NotRequired[list[ModelCoingeckoChartPoint]],
    'points_count': NotRequired[int],
    'range': NotRequired[str],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoChartPoint = TypedDict('ModelCoingeckoChartPoint', {
    'datetime': NotRequired[str],
    'price': NotRequired[float],
    'timestamp': NotRequired[int],
}, total=False)

ModelCoingeckoCoinResponseDoc = TypedDict('ModelCoingeckoCoinResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoCoinResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoCoinResponse = TypedDict('ModelCoingeckoCoinResponse', {
    'categories': NotRequired[list[str]],
    'change_1h_percent': NotRequired[float],
    'change_24h_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'circulating_supply': NotRequired[float],
    'fetched_at': NotRequired[str],
    'fully_diluted_valuation': NotRequired[float],
    'id': NotRequired[str],
    'links': NotRequired[dict[str, str]],
    'market_cap': NotRequired[float],
    'max_supply': NotRequired[float],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'source_url': NotRequired[str],
    'symbol': NotRequired[str],
    'total_supply': NotRequired[float],
    'volume_24h': NotRequired[float],
}, total=False)

ModelCoingeckoChainDetailResponseDoc = TypedDict('ModelCoingeckoChainDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoChainDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoChainDetailResponse = TypedDict('ModelCoingeckoChainDetailResponse', {
    'coins': NotRequired[list[ModelCoingeckoCategoryCoinRow]],
    'collections': NotRequired[list[ModelCoingeckoNftcollectionRow]],
    'exchanges': NotRequired[list[ModelCoingeckoChainExchangeRow]],
    'fetched_at': NotRequired[str],
    'id': NotRequired[str],
    'limit': NotRequired[int],
    'name': NotRequired[str],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoChainExchangeRow = TypedDict('ModelCoingeckoChainExchangeRow', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'market_share_percent': NotRequired[float],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'url': NotRequired[str],
    'volume_24h': NotRequired[float],
    'volume_24h_text': NotRequired[str],
}, total=False)

ModelCoingeckoCategoryCoinRow = TypedDict('ModelCoingeckoCategoryCoinRow', {
    'change_1h_percent': NotRequired[float],
    'change_24h_percent': NotRequired[float],
    'change_30d_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'fully_diluted_valuation': NotRequired[float],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'market_cap': NotRequired[float],
    'market_cap_fdv_ratio': NotRequired[float],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'rank': NotRequired[int],
    'symbol': NotRequired[str],
    'url': NotRequired[str],
    'volume_24h': NotRequired[float],
}, total=False)

ModelCoingeckoChainsResponseDoc = TypedDict('ModelCoingeckoChainsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoChainsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoChainsResponse = TypedDict('ModelCoingeckoChainsResponse', {
    'chains': NotRequired[list[ModelCoingeckoChainRow]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoChainRow = TypedDict('ModelCoingeckoChainRow', {
    'change_24h_percent': NotRequired[float],
    'change_30d_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'coin_count': NotRequired[int],
    'dominance_percent': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'top_gainers': NotRequired[list[str]],
    'tvl': NotRequired[float],
    'url': NotRequired[str],
    'volume_24h': NotRequired[float],
}, total=False)

ModelCoingeckoCategoryCoinsResponseDoc = TypedDict('ModelCoingeckoCategoryCoinsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoCategoryCoinsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoCategoryCoinsResponse = TypedDict('ModelCoingeckoCategoryCoinsResponse', {
    'coins': NotRequired[list[ModelCoingeckoCategoryCoinRow]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'name': NotRequired[str],
    'page': NotRequired[int],
    'slug': NotRequired[str],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoCategoriesResponseDoc = TypedDict('ModelCoingeckoCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCoingeckoCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCoingeckoCategoriesResponse = TypedDict('ModelCoingeckoCategoriesResponse', {
    'categories': NotRequired[list[ModelCoingeckoCategoryRow]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
    'vs_currency': NotRequired[str],
}, total=False)

ModelCoingeckoCategoryRow = TypedDict('ModelCoingeckoCategoryRow', {
    'change_1h_percent': NotRequired[float],
    'change_24h_percent': NotRequired[float],
    'change_7d_percent': NotRequired[float],
    'coin_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'market_cap': NotRequired[float],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'slug': NotRequired[str],
    'url': NotRequired[str],
    'volume_24h': NotRequired[float],
}, total=False)

CoingeckoCategoriesResponse = ModelCoingeckoCategoriesResponseDoc
CoingeckoCategoriesParams = TypedDict('CoingeckoCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCategoryCoinsResponse = ModelCoingeckoCategoryCoinsResponseDoc
CoingeckoCategoryCoinsParams = TypedDict('CoingeckoCategoryCoinsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoChainsResponse = ModelCoingeckoChainsResponseDoc
CoingeckoChainsParams = TypedDict('CoingeckoChainsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoChainResponse = ModelCoingeckoChainDetailResponseDoc
CoingeckoChainParams = TypedDict('CoingeckoChainParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCoinResponse = ModelCoingeckoCoinResponseDoc
CoingeckoCoinParams = TypedDict('CoingeckoCoinParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCoinAnalysisResponse = ModelCoingeckoAnalysisResponseDoc
CoingeckoCoinAnalysisParams = TypedDict('CoingeckoCoinAnalysisParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
    'range': NotRequired[Literal['24h', 'max']],
    'include_annotations': NotRequired[bool],
}, total=False)

CoingeckoExchangeResponse = ModelCoingeckoExchangeDetailResponseDoc
CoingeckoExchangeParams = TypedDict('CoingeckoExchangeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoExchangesResponse = ModelCoingeckoExchangesResponseDoc
CoingeckoExchangesParams = TypedDict('CoingeckoExchangesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': NotRequired[Literal['spot', 'dex', 'derivatives', 'perp_dex']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoGainersLosersResponse = ModelCoingeckoGainersLosersResponseDoc
CoingeckoGainersLosersParams = TypedDict('CoingeckoGainersLosersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoGlobalResponse = ModelCoingeckoGlobalResponseDoc
CoingeckoGlobalParams = TypedDict('CoingeckoGlobalParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CoingeckoGlobalChartsResponse = ModelCoingeckoGlobalChartsResponseDoc
CoingeckoGlobalChartsParams = TypedDict('CoingeckoGlobalChartsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': NotRequired[Literal['total_market_cap', 'bitcoin_dominance', 'altcoin_market_cap', 'defi_market_cap']],
    'range': NotRequired[Literal['24h', '7d', '14d', '30d', '90d', '1y', 'max']],
    'limit': NotRequired[int],
}, total=False)

CoingeckoLearnArticlesResponse = ModelCoingeckoLearnArticlesResponseDoc
CoingeckoLearnArticlesParams = TypedDict('CoingeckoLearnArticlesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[Literal['all', 'latest', 'airdrop-guides', 'coins-and-tokens', 'guides', 'wallets-and-bridges', 'api', 'reviews']],
    'limit': NotRequired[int],
}, total=False)

CoingeckoMarketsResponse = ModelCoingeckoMarketsResponseDoc
CoingeckoMarketsParams = TypedDict('CoingeckoMarketsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNewCoinsResponse = ModelCoingeckoNewCoinsResponseDoc
CoingeckoNewCoinsParams = TypedDict('CoingeckoNewCoinsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNewsResponse = ModelCoingeckoNewsResponseDoc
CoingeckoNewsParams = TypedDict('CoingeckoNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

CoingeckoNftCategoryResponse = ModelCoingeckoNftCategoryResponseDoc
CoingeckoNftCategoryParams = TypedDict('CoingeckoNftCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNftsResponse = ModelCoingeckoNftsResponseDoc
CoingeckoNftsParams = TypedDict('CoingeckoNftsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoSearchResponse = ModelCoingeckoSearchResponseDoc
CoingeckoSearchParams = TypedDict('CoingeckoSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

CoingeckoTokenUnlocksResponse = ModelCoingeckoTokenUnlocksResponseDoc
CoingeckoTokenUnlocksParams = TypedDict('CoingeckoTokenUnlocksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

CoingeckoTreasuriesResponse = ModelCoingeckoTreasuriesResponseDoc
CoingeckoTreasuriesParams = TypedDict('CoingeckoTreasuriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'asset': NotRequired[Literal['all', 'bitcoin', 'ethereum', 'solana', 'bnb', 'xrp', 'tron']],
    'holder_type': NotRequired[Literal['all', 'companies', 'governments']],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoTrendingResponse = ModelCoingeckoTrendingResponseDoc
CoingeckoTrendingParams = TypedDict('CoingeckoTrendingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

class CoingeckoGroup:
    @overload
    def categories(self, **params: Unpack[CoingeckoCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CoingeckoCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CoingeckoCategoriesDefaultParams]) -> CoingeckoCategoriesResponse: ...
    @overload
    def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsStreamParams]) -> BinaryIO: ...
    @overload
    def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsTextResponseParams]) -> str: ...
    @overload
    def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsDefaultParams]) -> CoingeckoCategoryCoinsResponse: ...
    @overload
    def chains(self, **params: Unpack[CoingeckoChainsStreamParams]) -> BinaryIO: ...
    @overload
    def chains(self, **params: Unpack[CoingeckoChainsTextResponseParams]) -> str: ...
    @overload
    def chains(self, **params: Unpack[CoingeckoChainsDefaultParams]) -> CoingeckoChainsResponse: ...
    @overload
    def chain(self, **params: Unpack[CoingeckoChainStreamParams]) -> BinaryIO: ...
    @overload
    def chain(self, **params: Unpack[CoingeckoChainTextResponseParams]) -> str: ...
    @overload
    def chain(self, **params: Unpack[CoingeckoChainDefaultParams]) -> CoingeckoChainResponse: ...
    @overload
    def coin(self, **params: Unpack[CoingeckoCoinStreamParams]) -> BinaryIO: ...
    @overload
    def coin(self, **params: Unpack[CoingeckoCoinTextResponseParams]) -> str: ...
    @overload
    def coin(self, **params: Unpack[CoingeckoCoinDefaultParams]) -> CoingeckoCoinResponse: ...
    @overload
    def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisTextResponseParams]) -> str: ...
    @overload
    def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisDefaultParams]) -> CoingeckoCoinAnalysisResponse: ...
    @overload
    def exchange(self, **params: Unpack[CoingeckoExchangeStreamParams]) -> BinaryIO: ...
    @overload
    def exchange(self, **params: Unpack[CoingeckoExchangeTextResponseParams]) -> str: ...
    @overload
    def exchange(self, **params: Unpack[CoingeckoExchangeDefaultParams]) -> CoingeckoExchangeResponse: ...
    @overload
    def exchanges(self, **params: Unpack[CoingeckoExchangesStreamParams]) -> BinaryIO: ...
    @overload
    def exchanges(self, **params: Unpack[CoingeckoExchangesTextResponseParams]) -> str: ...
    @overload
    def exchanges(self, **params: Unpack[CoingeckoExchangesDefaultParams]) -> CoingeckoExchangesResponse: ...
    @overload
    def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersStreamParams]) -> BinaryIO: ...
    @overload
    def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersTextResponseParams]) -> str: ...
    @overload
    def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersDefaultParams]) -> CoingeckoGainersLosersResponse: ...
    @overload
    def global_(self, **params: Unpack[CoingeckoGlobalStreamParams]) -> BinaryIO: ...
    @overload
    def global_(self, **params: Unpack[CoingeckoGlobalTextResponseParams]) -> str: ...
    @overload
    def global_(self, **params: Unpack[CoingeckoGlobalDefaultParams]) -> CoingeckoGlobalResponse: ...
    @overload
    def global_charts(self, **params: Unpack[CoingeckoGlobalChartsStreamParams]) -> BinaryIO: ...
    @overload
    def global_charts(self, **params: Unpack[CoingeckoGlobalChartsTextResponseParams]) -> str: ...
    @overload
    def global_charts(self, **params: Unpack[CoingeckoGlobalChartsDefaultParams]) -> CoingeckoGlobalChartsResponse: ...
    @overload
    def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesStreamParams]) -> BinaryIO: ...
    @overload
    def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesTextResponseParams]) -> str: ...
    @overload
    def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesDefaultParams]) -> CoingeckoLearnArticlesResponse: ...
    @overload
    def markets(self, **params: Unpack[CoingeckoMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def markets(self, **params: Unpack[CoingeckoMarketsTextResponseParams]) -> str: ...
    @overload
    def markets(self, **params: Unpack[CoingeckoMarketsDefaultParams]) -> CoingeckoMarketsResponse: ...
    @overload
    def new_coins(self, **params: Unpack[CoingeckoNewCoinsStreamParams]) -> BinaryIO: ...
    @overload
    def new_coins(self, **params: Unpack[CoingeckoNewCoinsTextResponseParams]) -> str: ...
    @overload
    def new_coins(self, **params: Unpack[CoingeckoNewCoinsDefaultParams]) -> CoingeckoNewCoinsResponse: ...
    @overload
    def news(self, **params: Unpack[CoingeckoNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[CoingeckoNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[CoingeckoNewsDefaultParams]) -> CoingeckoNewsResponse: ...
    @overload
    def nft_category(self, **params: Unpack[CoingeckoNftCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def nft_category(self, **params: Unpack[CoingeckoNftCategoryTextResponseParams]) -> str: ...
    @overload
    def nft_category(self, **params: Unpack[CoingeckoNftCategoryDefaultParams]) -> CoingeckoNftCategoryResponse: ...
    @overload
    def nfts(self, **params: Unpack[CoingeckoNftsStreamParams]) -> BinaryIO: ...
    @overload
    def nfts(self, **params: Unpack[CoingeckoNftsTextResponseParams]) -> str: ...
    @overload
    def nfts(self, **params: Unpack[CoingeckoNftsDefaultParams]) -> CoingeckoNftsResponse: ...
    @overload
    def search(self, **params: Unpack[CoingeckoSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CoingeckoSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CoingeckoSearchDefaultParams]) -> CoingeckoSearchResponse: ...
    @overload
    def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksStreamParams]) -> BinaryIO: ...
    @overload
    def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksTextResponseParams]) -> str: ...
    @overload
    def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksDefaultParams]) -> CoingeckoTokenUnlocksResponse: ...
    @overload
    def treasuries(self, **params: Unpack[CoingeckoTreasuriesStreamParams]) -> BinaryIO: ...
    @overload
    def treasuries(self, **params: Unpack[CoingeckoTreasuriesTextResponseParams]) -> str: ...
    @overload
    def treasuries(self, **params: Unpack[CoingeckoTreasuriesDefaultParams]) -> CoingeckoTreasuriesResponse: ...
    @overload
    def trending(self, **params: Unpack[CoingeckoTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[CoingeckoTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[CoingeckoTrendingDefaultParams]) -> CoingeckoTrendingResponse: ...

OperationId = Literal[
    'coingecko-categories',
    'coingecko-category-coins',
    'coingecko-chains',
    'coingecko-chain',
    'coingecko-coin',
    'coingecko-coin-analysis',
    'coingecko-exchange',
    'coingecko-exchanges',
    'coingecko-gainers-losers',
    'coingecko-global',
    'coingecko-global-charts',
    'coingecko-learn-articles',
    'coingecko-markets',
    'coingecko-new-coins',
    'coingecko-news',
    'coingecko-nft-category',
    'coingecko-nfts',
    'coingecko-search',
    'coingecko-token-unlocks',
    'coingecko-treasuries',
    'coingecko-trending',
]

class CrawloraClient:
    coingecko: CoingeckoGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-categories'],
        params: CoingeckoCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-category-coins'],
        params: CoingeckoCategoryCoinsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoCategoryCoinsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-chains'],
        params: CoingeckoChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoChainsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-chain'],
        params: CoingeckoChainParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoChainResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-coin'],
        params: CoingeckoCoinParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoCoinResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-coin-analysis'],
        params: CoingeckoCoinAnalysisParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoCoinAnalysisResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-exchange'],
        params: CoingeckoExchangeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoExchangeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-exchanges'],
        params: CoingeckoExchangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoExchangesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-gainers-losers'],
        params: CoingeckoGainersLosersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoGainersLosersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-global'],
        params: CoingeckoGlobalParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoGlobalResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-global-charts'],
        params: CoingeckoGlobalChartsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoGlobalChartsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-learn-articles'],
        params: CoingeckoLearnArticlesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoLearnArticlesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-markets'],
        params: CoingeckoMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoMarketsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-new-coins'],
        params: CoingeckoNewCoinsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoNewCoinsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-news'],
        params: CoingeckoNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-nft-category'],
        params: CoingeckoNftCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoNftCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-nfts'],
        params: CoingeckoNftsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoNftsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-search'],
        params: CoingeckoSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-token-unlocks'],
        params: CoingeckoTokenUnlocksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoTokenUnlocksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-treasuries'],
        params: CoingeckoTreasuriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoTreasuriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['coingecko-trending'],
        params: CoingeckoTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoTrendingResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-categories'],
        params: CoingeckoCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-category-coins'],
        params: CoingeckoCategoryCoinsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoCategoryCoinsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-chains'],
        params: CoingeckoChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoChainsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-chain'],
        params: CoingeckoChainParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoChainResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-coin'],
        params: CoingeckoCoinParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoCoinResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-coin-analysis'],
        params: CoingeckoCoinAnalysisParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoCoinAnalysisResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-exchange'],
        params: CoingeckoExchangeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoExchangeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-exchanges'],
        params: CoingeckoExchangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoExchangesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-gainers-losers'],
        params: CoingeckoGainersLosersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoGainersLosersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-global'],
        params: CoingeckoGlobalParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoGlobalResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-global-charts'],
        params: CoingeckoGlobalChartsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoGlobalChartsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-learn-articles'],
        params: CoingeckoLearnArticlesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoLearnArticlesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-markets'],
        params: CoingeckoMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoMarketsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-new-coins'],
        params: CoingeckoNewCoinsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoNewCoinsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-news'],
        params: CoingeckoNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-nft-category'],
        params: CoingeckoNftCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoNftCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-nfts'],
        params: CoingeckoNftsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoNftsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-search'],
        params: CoingeckoSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-token-unlocks'],
        params: CoingeckoTokenUnlocksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoTokenUnlocksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-treasuries'],
        params: CoingeckoTreasuriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoTreasuriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['coingecko-trending'],
        params: CoingeckoTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CoingeckoTrendingResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CoinGeckoClient(CrawloraClient):
    def __enter__(self) -> CoinGeckoClient: ...
    @overload
    def categories(self, **params: Unpack[CoingeckoCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[CoingeckoCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[CoingeckoCategoriesDefaultParams]) -> CoingeckoCategoriesResponse: ...
    @overload
    def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsStreamParams]) -> BinaryIO: ...
    @overload
    def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsTextResponseParams]) -> str: ...
    @overload
    def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsDefaultParams]) -> CoingeckoCategoryCoinsResponse: ...
    @overload
    def chains(self, **params: Unpack[CoingeckoChainsStreamParams]) -> BinaryIO: ...
    @overload
    def chains(self, **params: Unpack[CoingeckoChainsTextResponseParams]) -> str: ...
    @overload
    def chains(self, **params: Unpack[CoingeckoChainsDefaultParams]) -> CoingeckoChainsResponse: ...
    @overload
    def chain(self, **params: Unpack[CoingeckoChainStreamParams]) -> BinaryIO: ...
    @overload
    def chain(self, **params: Unpack[CoingeckoChainTextResponseParams]) -> str: ...
    @overload
    def chain(self, **params: Unpack[CoingeckoChainDefaultParams]) -> CoingeckoChainResponse: ...
    @overload
    def coin(self, **params: Unpack[CoingeckoCoinStreamParams]) -> BinaryIO: ...
    @overload
    def coin(self, **params: Unpack[CoingeckoCoinTextResponseParams]) -> str: ...
    @overload
    def coin(self, **params: Unpack[CoingeckoCoinDefaultParams]) -> CoingeckoCoinResponse: ...
    @overload
    def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisTextResponseParams]) -> str: ...
    @overload
    def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisDefaultParams]) -> CoingeckoCoinAnalysisResponse: ...
    @overload
    def exchange(self, **params: Unpack[CoingeckoExchangeStreamParams]) -> BinaryIO: ...
    @overload
    def exchange(self, **params: Unpack[CoingeckoExchangeTextResponseParams]) -> str: ...
    @overload
    def exchange(self, **params: Unpack[CoingeckoExchangeDefaultParams]) -> CoingeckoExchangeResponse: ...
    @overload
    def exchanges(self, **params: Unpack[CoingeckoExchangesStreamParams]) -> BinaryIO: ...
    @overload
    def exchanges(self, **params: Unpack[CoingeckoExchangesTextResponseParams]) -> str: ...
    @overload
    def exchanges(self, **params: Unpack[CoingeckoExchangesDefaultParams]) -> CoingeckoExchangesResponse: ...
    @overload
    def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersStreamParams]) -> BinaryIO: ...
    @overload
    def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersTextResponseParams]) -> str: ...
    @overload
    def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersDefaultParams]) -> CoingeckoGainersLosersResponse: ...
    @overload
    def global_(self, **params: Unpack[CoingeckoGlobalStreamParams]) -> BinaryIO: ...
    @overload
    def global_(self, **params: Unpack[CoingeckoGlobalTextResponseParams]) -> str: ...
    @overload
    def global_(self, **params: Unpack[CoingeckoGlobalDefaultParams]) -> CoingeckoGlobalResponse: ...
    @overload
    def global_charts(self, **params: Unpack[CoingeckoGlobalChartsStreamParams]) -> BinaryIO: ...
    @overload
    def global_charts(self, **params: Unpack[CoingeckoGlobalChartsTextResponseParams]) -> str: ...
    @overload
    def global_charts(self, **params: Unpack[CoingeckoGlobalChartsDefaultParams]) -> CoingeckoGlobalChartsResponse: ...
    @overload
    def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesStreamParams]) -> BinaryIO: ...
    @overload
    def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesTextResponseParams]) -> str: ...
    @overload
    def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesDefaultParams]) -> CoingeckoLearnArticlesResponse: ...
    @overload
    def markets(self, **params: Unpack[CoingeckoMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def markets(self, **params: Unpack[CoingeckoMarketsTextResponseParams]) -> str: ...
    @overload
    def markets(self, **params: Unpack[CoingeckoMarketsDefaultParams]) -> CoingeckoMarketsResponse: ...
    @overload
    def new_coins(self, **params: Unpack[CoingeckoNewCoinsStreamParams]) -> BinaryIO: ...
    @overload
    def new_coins(self, **params: Unpack[CoingeckoNewCoinsTextResponseParams]) -> str: ...
    @overload
    def new_coins(self, **params: Unpack[CoingeckoNewCoinsDefaultParams]) -> CoingeckoNewCoinsResponse: ...
    @overload
    def news(self, **params: Unpack[CoingeckoNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[CoingeckoNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[CoingeckoNewsDefaultParams]) -> CoingeckoNewsResponse: ...
    @overload
    def nft_category(self, **params: Unpack[CoingeckoNftCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def nft_category(self, **params: Unpack[CoingeckoNftCategoryTextResponseParams]) -> str: ...
    @overload
    def nft_category(self, **params: Unpack[CoingeckoNftCategoryDefaultParams]) -> CoingeckoNftCategoryResponse: ...
    @overload
    def nfts(self, **params: Unpack[CoingeckoNftsStreamParams]) -> BinaryIO: ...
    @overload
    def nfts(self, **params: Unpack[CoingeckoNftsTextResponseParams]) -> str: ...
    @overload
    def nfts(self, **params: Unpack[CoingeckoNftsDefaultParams]) -> CoingeckoNftsResponse: ...
    @overload
    def search(self, **params: Unpack[CoingeckoSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CoingeckoSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CoingeckoSearchDefaultParams]) -> CoingeckoSearchResponse: ...
    @overload
    def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksStreamParams]) -> BinaryIO: ...
    @overload
    def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksTextResponseParams]) -> str: ...
    @overload
    def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksDefaultParams]) -> CoingeckoTokenUnlocksResponse: ...
    @overload
    def treasuries(self, **params: Unpack[CoingeckoTreasuriesStreamParams]) -> BinaryIO: ...
    @overload
    def treasuries(self, **params: Unpack[CoingeckoTreasuriesTextResponseParams]) -> str: ...
    @overload
    def treasuries(self, **params: Unpack[CoingeckoTreasuriesDefaultParams]) -> CoingeckoTreasuriesResponse: ...
    @overload
    def trending(self, **params: Unpack[CoingeckoTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[CoingeckoTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[CoingeckoTrendingDefaultParams]) -> CoingeckoTrendingResponse: ...

class AsyncCoinGeckoClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCoinGeckoClient: ...
    coingecko: _AsyncCoingeckoGroup
    @overload
    async def categories(self, **params: Unpack[CoingeckoCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CoingeckoCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CoingeckoCategoriesDefaultParams]) -> CoingeckoCategoriesResponse: ...
    @overload
    async def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsTextResponseParams]) -> str: ...
    @overload
    async def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsDefaultParams]) -> CoingeckoCategoryCoinsResponse: ...
    @overload
    async def chains(self, **params: Unpack[CoingeckoChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def chains(self, **params: Unpack[CoingeckoChainsTextResponseParams]) -> str: ...
    @overload
    async def chains(self, **params: Unpack[CoingeckoChainsDefaultParams]) -> CoingeckoChainsResponse: ...
    @overload
    async def chain(self, **params: Unpack[CoingeckoChainStreamParams]) -> BinaryIO: ...
    @overload
    async def chain(self, **params: Unpack[CoingeckoChainTextResponseParams]) -> str: ...
    @overload
    async def chain(self, **params: Unpack[CoingeckoChainDefaultParams]) -> CoingeckoChainResponse: ...
    @overload
    async def coin(self, **params: Unpack[CoingeckoCoinStreamParams]) -> BinaryIO: ...
    @overload
    async def coin(self, **params: Unpack[CoingeckoCoinTextResponseParams]) -> str: ...
    @overload
    async def coin(self, **params: Unpack[CoingeckoCoinDefaultParams]) -> CoingeckoCoinResponse: ...
    @overload
    async def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisTextResponseParams]) -> str: ...
    @overload
    async def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisDefaultParams]) -> CoingeckoCoinAnalysisResponse: ...
    @overload
    async def exchange(self, **params: Unpack[CoingeckoExchangeStreamParams]) -> BinaryIO: ...
    @overload
    async def exchange(self, **params: Unpack[CoingeckoExchangeTextResponseParams]) -> str: ...
    @overload
    async def exchange(self, **params: Unpack[CoingeckoExchangeDefaultParams]) -> CoingeckoExchangeResponse: ...
    @overload
    async def exchanges(self, **params: Unpack[CoingeckoExchangesStreamParams]) -> BinaryIO: ...
    @overload
    async def exchanges(self, **params: Unpack[CoingeckoExchangesTextResponseParams]) -> str: ...
    @overload
    async def exchanges(self, **params: Unpack[CoingeckoExchangesDefaultParams]) -> CoingeckoExchangesResponse: ...
    @overload
    async def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersStreamParams]) -> BinaryIO: ...
    @overload
    async def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersTextResponseParams]) -> str: ...
    @overload
    async def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersDefaultParams]) -> CoingeckoGainersLosersResponse: ...
    @overload
    async def global_(self, **params: Unpack[CoingeckoGlobalStreamParams]) -> BinaryIO: ...
    @overload
    async def global_(self, **params: Unpack[CoingeckoGlobalTextResponseParams]) -> str: ...
    @overload
    async def global_(self, **params: Unpack[CoingeckoGlobalDefaultParams]) -> CoingeckoGlobalResponse: ...
    @overload
    async def global_charts(self, **params: Unpack[CoingeckoGlobalChartsStreamParams]) -> BinaryIO: ...
    @overload
    async def global_charts(self, **params: Unpack[CoingeckoGlobalChartsTextResponseParams]) -> str: ...
    @overload
    async def global_charts(self, **params: Unpack[CoingeckoGlobalChartsDefaultParams]) -> CoingeckoGlobalChartsResponse: ...
    @overload
    async def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesStreamParams]) -> BinaryIO: ...
    @overload
    async def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesTextResponseParams]) -> str: ...
    @overload
    async def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesDefaultParams]) -> CoingeckoLearnArticlesResponse: ...
    @overload
    async def markets(self, **params: Unpack[CoingeckoMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def markets(self, **params: Unpack[CoingeckoMarketsTextResponseParams]) -> str: ...
    @overload
    async def markets(self, **params: Unpack[CoingeckoMarketsDefaultParams]) -> CoingeckoMarketsResponse: ...
    @overload
    async def new_coins(self, **params: Unpack[CoingeckoNewCoinsStreamParams]) -> BinaryIO: ...
    @overload
    async def new_coins(self, **params: Unpack[CoingeckoNewCoinsTextResponseParams]) -> str: ...
    @overload
    async def new_coins(self, **params: Unpack[CoingeckoNewCoinsDefaultParams]) -> CoingeckoNewCoinsResponse: ...
    @overload
    async def news(self, **params: Unpack[CoingeckoNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[CoingeckoNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[CoingeckoNewsDefaultParams]) -> CoingeckoNewsResponse: ...
    @overload
    async def nft_category(self, **params: Unpack[CoingeckoNftCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def nft_category(self, **params: Unpack[CoingeckoNftCategoryTextResponseParams]) -> str: ...
    @overload
    async def nft_category(self, **params: Unpack[CoingeckoNftCategoryDefaultParams]) -> CoingeckoNftCategoryResponse: ...
    @overload
    async def nfts(self, **params: Unpack[CoingeckoNftsStreamParams]) -> BinaryIO: ...
    @overload
    async def nfts(self, **params: Unpack[CoingeckoNftsTextResponseParams]) -> str: ...
    @overload
    async def nfts(self, **params: Unpack[CoingeckoNftsDefaultParams]) -> CoingeckoNftsResponse: ...
    @overload
    async def search(self, **params: Unpack[CoingeckoSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CoingeckoSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CoingeckoSearchDefaultParams]) -> CoingeckoSearchResponse: ...
    @overload
    async def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksStreamParams]) -> BinaryIO: ...
    @overload
    async def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksTextResponseParams]) -> str: ...
    @overload
    async def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksDefaultParams]) -> CoingeckoTokenUnlocksResponse: ...
    @overload
    async def treasuries(self, **params: Unpack[CoingeckoTreasuriesStreamParams]) -> BinaryIO: ...
    @overload
    async def treasuries(self, **params: Unpack[CoingeckoTreasuriesTextResponseParams]) -> str: ...
    @overload
    async def treasuries(self, **params: Unpack[CoingeckoTreasuriesDefaultParams]) -> CoingeckoTreasuriesResponse: ...
    @overload
    async def trending(self, **params: Unpack[CoingeckoTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[CoingeckoTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[CoingeckoTrendingDefaultParams]) -> CoingeckoTrendingResponse: ...

class _AsyncCoingeckoGroup:
    @overload
    async def categories(self, **params: Unpack[CoingeckoCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[CoingeckoCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[CoingeckoCategoriesDefaultParams]) -> CoingeckoCategoriesResponse: ...
    @overload
    async def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsTextResponseParams]) -> str: ...
    @overload
    async def category_coins(self, **params: Unpack[CoingeckoCategoryCoinsDefaultParams]) -> CoingeckoCategoryCoinsResponse: ...
    @overload
    async def chains(self, **params: Unpack[CoingeckoChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def chains(self, **params: Unpack[CoingeckoChainsTextResponseParams]) -> str: ...
    @overload
    async def chains(self, **params: Unpack[CoingeckoChainsDefaultParams]) -> CoingeckoChainsResponse: ...
    @overload
    async def chain(self, **params: Unpack[CoingeckoChainStreamParams]) -> BinaryIO: ...
    @overload
    async def chain(self, **params: Unpack[CoingeckoChainTextResponseParams]) -> str: ...
    @overload
    async def chain(self, **params: Unpack[CoingeckoChainDefaultParams]) -> CoingeckoChainResponse: ...
    @overload
    async def coin(self, **params: Unpack[CoingeckoCoinStreamParams]) -> BinaryIO: ...
    @overload
    async def coin(self, **params: Unpack[CoingeckoCoinTextResponseParams]) -> str: ...
    @overload
    async def coin(self, **params: Unpack[CoingeckoCoinDefaultParams]) -> CoingeckoCoinResponse: ...
    @overload
    async def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisTextResponseParams]) -> str: ...
    @overload
    async def coin_analysis(self, **params: Unpack[CoingeckoCoinAnalysisDefaultParams]) -> CoingeckoCoinAnalysisResponse: ...
    @overload
    async def exchange(self, **params: Unpack[CoingeckoExchangeStreamParams]) -> BinaryIO: ...
    @overload
    async def exchange(self, **params: Unpack[CoingeckoExchangeTextResponseParams]) -> str: ...
    @overload
    async def exchange(self, **params: Unpack[CoingeckoExchangeDefaultParams]) -> CoingeckoExchangeResponse: ...
    @overload
    async def exchanges(self, **params: Unpack[CoingeckoExchangesStreamParams]) -> BinaryIO: ...
    @overload
    async def exchanges(self, **params: Unpack[CoingeckoExchangesTextResponseParams]) -> str: ...
    @overload
    async def exchanges(self, **params: Unpack[CoingeckoExchangesDefaultParams]) -> CoingeckoExchangesResponse: ...
    @overload
    async def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersStreamParams]) -> BinaryIO: ...
    @overload
    async def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersTextResponseParams]) -> str: ...
    @overload
    async def gainers_losers(self, **params: Unpack[CoingeckoGainersLosersDefaultParams]) -> CoingeckoGainersLosersResponse: ...
    @overload
    async def global_(self, **params: Unpack[CoingeckoGlobalStreamParams]) -> BinaryIO: ...
    @overload
    async def global_(self, **params: Unpack[CoingeckoGlobalTextResponseParams]) -> str: ...
    @overload
    async def global_(self, **params: Unpack[CoingeckoGlobalDefaultParams]) -> CoingeckoGlobalResponse: ...
    @overload
    async def global_charts(self, **params: Unpack[CoingeckoGlobalChartsStreamParams]) -> BinaryIO: ...
    @overload
    async def global_charts(self, **params: Unpack[CoingeckoGlobalChartsTextResponseParams]) -> str: ...
    @overload
    async def global_charts(self, **params: Unpack[CoingeckoGlobalChartsDefaultParams]) -> CoingeckoGlobalChartsResponse: ...
    @overload
    async def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesStreamParams]) -> BinaryIO: ...
    @overload
    async def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesTextResponseParams]) -> str: ...
    @overload
    async def learn_articles(self, **params: Unpack[CoingeckoLearnArticlesDefaultParams]) -> CoingeckoLearnArticlesResponse: ...
    @overload
    async def markets(self, **params: Unpack[CoingeckoMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def markets(self, **params: Unpack[CoingeckoMarketsTextResponseParams]) -> str: ...
    @overload
    async def markets(self, **params: Unpack[CoingeckoMarketsDefaultParams]) -> CoingeckoMarketsResponse: ...
    @overload
    async def new_coins(self, **params: Unpack[CoingeckoNewCoinsStreamParams]) -> BinaryIO: ...
    @overload
    async def new_coins(self, **params: Unpack[CoingeckoNewCoinsTextResponseParams]) -> str: ...
    @overload
    async def new_coins(self, **params: Unpack[CoingeckoNewCoinsDefaultParams]) -> CoingeckoNewCoinsResponse: ...
    @overload
    async def news(self, **params: Unpack[CoingeckoNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[CoingeckoNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[CoingeckoNewsDefaultParams]) -> CoingeckoNewsResponse: ...
    @overload
    async def nft_category(self, **params: Unpack[CoingeckoNftCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def nft_category(self, **params: Unpack[CoingeckoNftCategoryTextResponseParams]) -> str: ...
    @overload
    async def nft_category(self, **params: Unpack[CoingeckoNftCategoryDefaultParams]) -> CoingeckoNftCategoryResponse: ...
    @overload
    async def nfts(self, **params: Unpack[CoingeckoNftsStreamParams]) -> BinaryIO: ...
    @overload
    async def nfts(self, **params: Unpack[CoingeckoNftsTextResponseParams]) -> str: ...
    @overload
    async def nfts(self, **params: Unpack[CoingeckoNftsDefaultParams]) -> CoingeckoNftsResponse: ...
    @overload
    async def search(self, **params: Unpack[CoingeckoSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CoingeckoSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CoingeckoSearchDefaultParams]) -> CoingeckoSearchResponse: ...
    @overload
    async def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksStreamParams]) -> BinaryIO: ...
    @overload
    async def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksTextResponseParams]) -> str: ...
    @overload
    async def token_unlocks(self, **params: Unpack[CoingeckoTokenUnlocksDefaultParams]) -> CoingeckoTokenUnlocksResponse: ...
    @overload
    async def treasuries(self, **params: Unpack[CoingeckoTreasuriesStreamParams]) -> BinaryIO: ...
    @overload
    async def treasuries(self, **params: Unpack[CoingeckoTreasuriesTextResponseParams]) -> str: ...
    @overload
    async def treasuries(self, **params: Unpack[CoingeckoTreasuriesDefaultParams]) -> CoingeckoTreasuriesResponse: ...
    @overload
    async def trending(self, **params: Unpack[CoingeckoTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[CoingeckoTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[CoingeckoTrendingDefaultParams]) -> CoingeckoTrendingResponse: ...

CoingeckoCategoriesDefaultParams = TypedDict('CoingeckoCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCategoriesTextResponseParams = TypedDict('CoingeckoCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCategoriesStreamParams = TypedDict('CoingeckoCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCategoryCoinsDefaultParams = TypedDict('CoingeckoCategoryCoinsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCategoryCoinsTextResponseParams = TypedDict('CoingeckoCategoryCoinsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCategoryCoinsStreamParams = TypedDict('CoingeckoCategoryCoinsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoChainsDefaultParams = TypedDict('CoingeckoChainsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoChainsTextResponseParams = TypedDict('CoingeckoChainsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoChainsStreamParams = TypedDict('CoingeckoChainsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoChainDefaultParams = TypedDict('CoingeckoChainDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoChainTextResponseParams = TypedDict('CoingeckoChainTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoChainStreamParams = TypedDict('CoingeckoChainStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCoinDefaultParams = TypedDict('CoingeckoCoinDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCoinTextResponseParams = TypedDict('CoingeckoCoinTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCoinStreamParams = TypedDict('CoingeckoCoinStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoCoinAnalysisDefaultParams = TypedDict('CoingeckoCoinAnalysisDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
    'range': NotRequired[Literal['24h', 'max']],
    'include_annotations': NotRequired[bool],
}, total=False)

CoingeckoCoinAnalysisTextResponseParams = TypedDict('CoingeckoCoinAnalysisTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
    'range': NotRequired[Literal['24h', 'max']],
    'include_annotations': NotRequired[bool],
}, total=False)

CoingeckoCoinAnalysisStreamParams = TypedDict('CoingeckoCoinAnalysisStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
    'range': NotRequired[Literal['24h', 'max']],
    'include_annotations': NotRequired[bool],
}, total=False)

CoingeckoExchangeDefaultParams = TypedDict('CoingeckoExchangeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoExchangeTextResponseParams = TypedDict('CoingeckoExchangeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoExchangeStreamParams = TypedDict('CoingeckoExchangeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoExchangesDefaultParams = TypedDict('CoingeckoExchangesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': NotRequired[Literal['spot', 'dex', 'derivatives', 'perp_dex']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoExchangesTextResponseParams = TypedDict('CoingeckoExchangesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': NotRequired[Literal['spot', 'dex', 'derivatives', 'perp_dex']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoExchangesStreamParams = TypedDict('CoingeckoExchangesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': NotRequired[Literal['spot', 'dex', 'derivatives', 'perp_dex']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoGainersLosersDefaultParams = TypedDict('CoingeckoGainersLosersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoGainersLosersTextResponseParams = TypedDict('CoingeckoGainersLosersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoGainersLosersStreamParams = TypedDict('CoingeckoGainersLosersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoGlobalDefaultParams = TypedDict('CoingeckoGlobalDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CoingeckoGlobalTextResponseParams = TypedDict('CoingeckoGlobalTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CoingeckoGlobalStreamParams = TypedDict('CoingeckoGlobalStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CoingeckoGlobalChartsDefaultParams = TypedDict('CoingeckoGlobalChartsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': NotRequired[Literal['total_market_cap', 'bitcoin_dominance', 'altcoin_market_cap', 'defi_market_cap']],
    'range': NotRequired[Literal['24h', '7d', '14d', '30d', '90d', '1y', 'max']],
    'limit': NotRequired[int],
}, total=False)

CoingeckoGlobalChartsTextResponseParams = TypedDict('CoingeckoGlobalChartsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': NotRequired[Literal['total_market_cap', 'bitcoin_dominance', 'altcoin_market_cap', 'defi_market_cap']],
    'range': NotRequired[Literal['24h', '7d', '14d', '30d', '90d', '1y', 'max']],
    'limit': NotRequired[int],
}, total=False)

CoingeckoGlobalChartsStreamParams = TypedDict('CoingeckoGlobalChartsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': NotRequired[Literal['total_market_cap', 'bitcoin_dominance', 'altcoin_market_cap', 'defi_market_cap']],
    'range': NotRequired[Literal['24h', '7d', '14d', '30d', '90d', '1y', 'max']],
    'limit': NotRequired[int],
}, total=False)

CoingeckoLearnArticlesDefaultParams = TypedDict('CoingeckoLearnArticlesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[Literal['all', 'latest', 'airdrop-guides', 'coins-and-tokens', 'guides', 'wallets-and-bridges', 'api', 'reviews']],
    'limit': NotRequired[int],
}, total=False)

CoingeckoLearnArticlesTextResponseParams = TypedDict('CoingeckoLearnArticlesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[Literal['all', 'latest', 'airdrop-guides', 'coins-and-tokens', 'guides', 'wallets-and-bridges', 'api', 'reviews']],
    'limit': NotRequired[int],
}, total=False)

CoingeckoLearnArticlesStreamParams = TypedDict('CoingeckoLearnArticlesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[Literal['all', 'latest', 'airdrop-guides', 'coins-and-tokens', 'guides', 'wallets-and-bridges', 'api', 'reviews']],
    'limit': NotRequired[int],
}, total=False)

CoingeckoMarketsDefaultParams = TypedDict('CoingeckoMarketsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoMarketsTextResponseParams = TypedDict('CoingeckoMarketsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoMarketsStreamParams = TypedDict('CoingeckoMarketsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNewCoinsDefaultParams = TypedDict('CoingeckoNewCoinsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNewCoinsTextResponseParams = TypedDict('CoingeckoNewCoinsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNewCoinsStreamParams = TypedDict('CoingeckoNewCoinsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNewsDefaultParams = TypedDict('CoingeckoNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

CoingeckoNewsTextResponseParams = TypedDict('CoingeckoNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

CoingeckoNewsStreamParams = TypedDict('CoingeckoNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

CoingeckoNftCategoryDefaultParams = TypedDict('CoingeckoNftCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNftCategoryTextResponseParams = TypedDict('CoingeckoNftCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNftCategoryStreamParams = TypedDict('CoingeckoNftCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNftsDefaultParams = TypedDict('CoingeckoNftsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNftsTextResponseParams = TypedDict('CoingeckoNftsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoNftsStreamParams = TypedDict('CoingeckoNftsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoSearchDefaultParams = TypedDict('CoingeckoSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

CoingeckoSearchTextResponseParams = TypedDict('CoingeckoSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

CoingeckoSearchStreamParams = TypedDict('CoingeckoSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

CoingeckoTokenUnlocksDefaultParams = TypedDict('CoingeckoTokenUnlocksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

CoingeckoTokenUnlocksTextResponseParams = TypedDict('CoingeckoTokenUnlocksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

CoingeckoTokenUnlocksStreamParams = TypedDict('CoingeckoTokenUnlocksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

CoingeckoTreasuriesDefaultParams = TypedDict('CoingeckoTreasuriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'asset': NotRequired[Literal['all', 'bitcoin', 'ethereum', 'solana', 'bnb', 'xrp', 'tron']],
    'holder_type': NotRequired[Literal['all', 'companies', 'governments']],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoTreasuriesTextResponseParams = TypedDict('CoingeckoTreasuriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'asset': NotRequired[Literal['all', 'bitcoin', 'ethereum', 'solana', 'bnb', 'xrp', 'tron']],
    'holder_type': NotRequired[Literal['all', 'companies', 'governments']],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoTreasuriesStreamParams = TypedDict('CoingeckoTreasuriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'asset': NotRequired[Literal['all', 'bitcoin', 'ethereum', 'solana', 'bnb', 'xrp', 'tron']],
    'holder_type': NotRequired[Literal['all', 'companies', 'governments']],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoTrendingDefaultParams = TypedDict('CoingeckoTrendingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoTrendingTextResponseParams = TypedDict('CoingeckoTrendingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)

CoingeckoTrendingStreamParams = TypedDict('CoingeckoTrendingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'vs_currency': NotRequired[Literal['btc', 'eth', 'ltc', 'bch', 'bnb', 'eos', 'xrp', 'xlm', 'link', 'dot', 'yfi', 'sol', 'usd', 'aed', 'ars', 'aud', 'bdt', 'bhd', 'bmd', 'brl', 'cad', 'chf', 'clp', 'cny', 'czk', 'dkk', 'eur', 'gbp', 'gel', 'hkd', 'huf', 'idr', 'ils', 'inr', 'jpy', 'krw', 'kwd', 'lkr', 'mmk', 'mxn', 'myr', 'ngn', 'nok', 'nzd', 'php', 'pkr', 'pln', 'rub', 'sar', 'sek', 'sgd', 'thb', 'try', 'twd', 'uah', 'vef', 'vnd', 'zar', 'xdr', 'xag', 'xau', 'bits', 'sats']],
}, total=False)
