require "json"
require "net/http"
require "uri"

module Crawlora
  module Coingecko
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"coingecko-categories": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-categories", "method": "GET", "params": [{"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-category-coins": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-category-coins", "method": "GET", "params": [{"description": "CoinGecko category slug such as stablecoins", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "stablecoins"}, {"description": "Page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/category/{slug}/coins", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-chain": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-chain", "method": "GET", "params": [{"description": "CoinGecko chain id such as ethereum", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "Rows per section to return, default 20, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/chains/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-chains": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-chains", "method": "GET", "params": [{"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-coin": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-coin", "method": "GET", "params": [{"description": "CoinGecko coin id such as bitcoin", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "bitcoin"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/coin/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-coin-analysis": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-coin-analysis", "method": "GET", "params": [{"description": "CoinGecko coin id such as bitcoin", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "bitcoin"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}, {"description": "Chart range", "enum": ["24h", "max"], "in": "query", "name": "range", "type": "string"}, {"description": "Fetch optional CoinGecko chart annotations", "in": "query", "name": "include_annotations", "type": "boolean"}], "path": "/coingecko/coin/{id}/analysis", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}, {"enum": ["24h", "max"], "in": "query", "name": "range", "type": "string"}, {"in": "query", "name": "include_annotations", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "coingecko-exchange": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-exchange", "method": "GET", "params": [{"description": "CoinGecko exchange id such as binance", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "binance"}, {"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/exchange/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-exchanges": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-exchanges", "method": "GET", "params": [{"description": "Exchange table kind, default spot", "enum": ["spot", "dex", "derivatives", "perp_dex"], "in": "query", "name": "kind", "type": "string"}, {"description": "Page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/exchanges", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["spot", "dex", "derivatives", "perp_dex"], "in": "query", "name": "kind", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-gainers-losers": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-gainers-losers", "method": "GET", "params": [{"description": "Rows per section to return, default 20, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/gainers-losers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-global": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-global", "method": "GET", "params": [], "path": "/coingecko/global", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "coingecko-global-charts": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-global-charts", "method": "GET", "params": [{"description": "Chart kind, default total_market_cap", "enum": ["total_market_cap", "bitcoin_dominance", "altcoin_market_cap", "defi_market_cap"], "in": "query", "name": "kind", "type": "string"}, {"description": "Chart range, default 90d", "enum": ["24h", "7d", "14d", "30d", "90d", "1y", "max"], "in": "query", "name": "range", "type": "string"}, {"description": "Rows per series to return, default 120, max 500", "in": "query", "name": "limit", "type": "integer"}], "path": "/coingecko/global/charts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["total_market_cap", "bitcoin_dominance", "altcoin_market_cap", "defi_market_cap"], "in": "query", "name": "kind", "type": "string"}, {"enum": ["24h", "7d", "14d", "30d", "90d", "1y", "max"], "in": "query", "name": "range", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "coingecko-learn-articles": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-learn-articles", "method": "GET", "params": [{"description": "Learn category, default all", "enum": ["all", "latest", "airdrop-guides", "coins-and-tokens", "guides", "wallets-and-bridges", "api", "reviews"], "in": "query", "name": "category", "type": "string"}, {"description": "Rows to return, default 20, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/coingecko/learn/articles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["all", "latest", "airdrop-guides", "coins-and-tokens", "guides", "wallets-and-bridges", "api", "reviews"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "coingecko-markets": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-markets", "method": "GET", "params": [{"description": "Page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/markets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-new-coins": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-new-coins", "method": "GET", "params": [{"description": "Page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/new-coins", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-news": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-news", "method": "GET", "params": [{"description": "Rows to return, default 20, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/coingecko/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "coingecko-nft-category": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-nft-category", "method": "GET", "params": [{"description": "CoinGecko NFT category slug such as metaverse", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "metaverse"}, {"description": "Page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/nft/category/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-nfts": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-nfts", "method": "GET", "params": [{"description": "Page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/nfts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-search": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-search", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "bitcoin"}, {"description": "Rows per section to return, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/coingecko/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "coingecko-token-unlocks": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-token-unlocks", "method": "GET", "params": [{"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}], "path": "/coingecko/token-unlocks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "coingecko-treasuries": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-treasuries", "method": "GET", "params": [{"description": "Treasury asset filter, default all", "enum": ["all", "bitcoin", "ethereum", "solana", "bnb", "xrp", "tron"], "in": "query", "name": "asset", "type": "string"}, {"description": "Treasury holder type filter, default all", "enum": ["all", "companies", "governments"], "in": "query", "name": "holder_type", "type": "string"}, {"description": "Rows to return, default 100, max 100", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/treasuries", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["all", "bitcoin", "ethereum", "solana", "bnb", "xrp", "tron"], "in": "query", "name": "asset", "type": "string"}, {"enum": ["all", "companies", "governments"], "in": "query", "name": "holder_type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "coingecko-trending": {"bodyParam": null, "bodyRequired": false, "id": "coingecko-trending", "method": "GET", "params": [{"description": "Rows per section to return, default 20, max 50", "in": "query", "name": "limit", "type": "integer"}, {"description": "Quote currency", "enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "path": "/coingecko/trending", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["btc", "eth", "ltc", "bch", "bnb", "eos", "xrp", "xlm", "link", "dot", "yfi", "sol", "usd", "aed", "ars", "aud", "bdt", "bhd", "bmd", "brl", "cad", "chf", "clp", "cny", "czk", "dkk", "eur", "gbp", "gel", "hkd", "huf", "idr", "ils", "inr", "jpy", "krw", "kwd", "lkr", "mmk", "mxn", "myr", "ngn", "nok", "nzd", "php", "pkr", "pln", "rub", "sar", "sek", "sgd", "thb", "try", "twd", "uah", "vef", "vnd", "zar", "xdr", "xag", "xau", "bits", "sats"], "in": "query", "name": "vs_currency", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["coingecko-categories", "coingecko-category-coins", "coingecko-chain", "coingecko-chains", "coingecko-coin", "coingecko-coin-analysis", "coingecko-exchange", "coingecko-exchanges", "coingecko-gainers-losers", "coingecko-global", "coingecko-global-charts", "coingecko-learn-articles", "coingecko-markets", "coingecko-new-coins", "coingecko-news", "coingecko-nft-category", "coingecko-nfts", "coingecko-search", "coingecko-token-unlocks", "coingecko-treasuries", "coingecko-trending"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-coingecko-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-categories', params, response_type: response_type)
      end
      define_method('category_coins') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-category-coins', params, response_type: response_type)
      end
      define_method('chains') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-chains', params, response_type: response_type)
      end
      define_method('chain') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-chain', params, response_type: response_type)
      end
      define_method('coin') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-coin', params, response_type: response_type)
      end
      define_method('coin_analysis') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-coin-analysis', params, response_type: response_type)
      end
      define_method('exchange') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-exchange', params, response_type: response_type)
      end
      define_method('exchanges') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-exchanges', params, response_type: response_type)
      end
      define_method('gainers_losers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-gainers-losers', params, response_type: response_type)
      end
      define_method('global_') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-global', params, response_type: response_type)
      end
      define_method('global_charts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-global-charts', params, response_type: response_type)
      end
      define_method('learn_articles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-learn-articles', params, response_type: response_type)
      end
      define_method('markets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-markets', params, response_type: response_type)
      end
      define_method('new_coins') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-new-coins', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-news', params, response_type: response_type)
      end
      define_method('nft_category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-nft-category', params, response_type: response_type)
      end
      define_method('nfts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-nfts', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-search', params, response_type: response_type)
      end
      define_method('token_unlocks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-token-unlocks', params, response_type: response_type)
      end
      define_method('treasuries') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-treasuries', params, response_type: response_type)
      end
      define_method('trending') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('coingecko-trending', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
