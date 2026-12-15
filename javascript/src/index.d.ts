import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class CoinGeckoClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["coingecko-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryCoins(params: OperationParamsMap["coingecko-category-coins"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chains(params?: OperationParamsMap["coingecko-chains"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chain(params: OperationParamsMap["coingecko-chain"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coin(params: OperationParamsMap["coingecko-coin"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coinAnalysis(params: OperationParamsMap["coingecko-coin-analysis"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  exchange(params: OperationParamsMap["coingecko-exchange"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  exchanges(params?: OperationParamsMap["coingecko-exchanges"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gainersLosers(params?: OperationParamsMap["coingecko-gainers-losers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  global(params?: OperationParamsMap["coingecko-global"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  globalCharts(params?: OperationParamsMap["coingecko-global-charts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  learnArticles(params?: OperationParamsMap["coingecko-learn-articles"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  markets(params?: OperationParamsMap["coingecko-markets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newCoins(params?: OperationParamsMap["coingecko-new-coins"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params?: OperationParamsMap["coingecko-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  nftCategory(params: OperationParamsMap["coingecko-nft-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  nfts(params?: OperationParamsMap["coingecko-nfts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["coingecko-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tokenUnlocks(params?: OperationParamsMap["coingecko-token-unlocks"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  treasuries(params?: OperationParamsMap["coingecko-treasuries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trending(params?: OperationParamsMap["coingecko-trending"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["coingecko-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryCoins(params: OperationParamsMap["coingecko-category-coins"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chains(params?: OperationParamsMap["coingecko-chains"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chain(params: OperationParamsMap["coingecko-chain"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coin(params: OperationParamsMap["coingecko-coin"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coinAnalysis(params: OperationParamsMap["coingecko-coin-analysis"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  exchange(params: OperationParamsMap["coingecko-exchange"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  exchanges(params?: OperationParamsMap["coingecko-exchanges"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gainersLosers(params?: OperationParamsMap["coingecko-gainers-losers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  global(params?: OperationParamsMap["coingecko-global"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  globalCharts(params?: OperationParamsMap["coingecko-global-charts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  learnArticles(params?: OperationParamsMap["coingecko-learn-articles"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  markets(params?: OperationParamsMap["coingecko-markets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newCoins(params?: OperationParamsMap["coingecko-new-coins"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params?: OperationParamsMap["coingecko-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  nftCategory(params: OperationParamsMap["coingecko-nft-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  nfts(params?: OperationParamsMap["coingecko-nfts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["coingecko-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tokenUnlocks(params?: OperationParamsMap["coingecko-token-unlocks"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  treasuries(params?: OperationParamsMap["coingecko-treasuries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trending(params?: OperationParamsMap["coingecko-trending"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  categories(...args: OperationRequestArgs<"coingecko-categories">): Promise<OperationResponseMap["coingecko-categories"]>;
  categoryCoins(...args: OperationRequestArgs<"coingecko-category-coins">): Promise<OperationResponseMap["coingecko-category-coins"]>;
  chains(...args: OperationRequestArgs<"coingecko-chains">): Promise<OperationResponseMap["coingecko-chains"]>;
  chain(...args: OperationRequestArgs<"coingecko-chain">): Promise<OperationResponseMap["coingecko-chain"]>;
  coin(...args: OperationRequestArgs<"coingecko-coin">): Promise<OperationResponseMap["coingecko-coin"]>;
  coinAnalysis(...args: OperationRequestArgs<"coingecko-coin-analysis">): Promise<OperationResponseMap["coingecko-coin-analysis"]>;
  exchange(...args: OperationRequestArgs<"coingecko-exchange">): Promise<OperationResponseMap["coingecko-exchange"]>;
  exchanges(...args: OperationRequestArgs<"coingecko-exchanges">): Promise<OperationResponseMap["coingecko-exchanges"]>;
  gainersLosers(...args: OperationRequestArgs<"coingecko-gainers-losers">): Promise<OperationResponseMap["coingecko-gainers-losers"]>;
  global(...args: OperationRequestArgs<"coingecko-global">): Promise<OperationResponseMap["coingecko-global"]>;
  globalCharts(...args: OperationRequestArgs<"coingecko-global-charts">): Promise<OperationResponseMap["coingecko-global-charts"]>;
  learnArticles(...args: OperationRequestArgs<"coingecko-learn-articles">): Promise<OperationResponseMap["coingecko-learn-articles"]>;
  markets(...args: OperationRequestArgs<"coingecko-markets">): Promise<OperationResponseMap["coingecko-markets"]>;
  newCoins(...args: OperationRequestArgs<"coingecko-new-coins">): Promise<OperationResponseMap["coingecko-new-coins"]>;
  news(...args: OperationRequestArgs<"coingecko-news">): Promise<OperationResponseMap["coingecko-news"]>;
  nftCategory(...args: OperationRequestArgs<"coingecko-nft-category">): Promise<OperationResponseMap["coingecko-nft-category"]>;
  nfts(...args: OperationRequestArgs<"coingecko-nfts">): Promise<OperationResponseMap["coingecko-nfts"]>;
  search(...args: OperationRequestArgs<"coingecko-search">): Promise<OperationResponseMap["coingecko-search"]>;
  tokenUnlocks(...args: OperationRequestArgs<"coingecko-token-unlocks">): Promise<OperationResponseMap["coingecko-token-unlocks"]>;
  treasuries(...args: OperationRequestArgs<"coingecko-treasuries">): Promise<OperationResponseMap["coingecko-treasuries"]>;
  trending(...args: OperationRequestArgs<"coingecko-trending">): Promise<OperationResponseMap["coingecko-trending"]>;
}
export { CoinGeckoClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default CoinGeckoClient;
