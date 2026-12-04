# SerpApi, Serper, Brave and DataForSEO drop-in

[SpecStream](https://specstream.ai/?src=gh-serp-dropin), the live web data engine, answers SerpApi, Serper, the Brave Search API and DataForSEO requests in each one's own JSON. Change the base address and the key. Your parser, your pagination and your tests stay as they are.

| You call | Set the base address to | Key goes | Reply you read |
|---|---|---|---|
| SerpApi `GET /search.json` | `https://api.specstream.ai/serpapi` | `api_key=` | `organic_results[]` |
| Serper `POST /search` | `https://api.specstream.ai/serper` | `X-API-KEY` | `organic[]` |
| Brave `GET /res/v1/web/search` | `https://api.specstream.ai` | `X-Subscription-Token` | `web.results[]` |
| DataForSEO `POST /v3/serp/google/organic/live/regular` | `https://api.specstream.ai/dataforseo` | Basic auth password, any login | `tasks[].result[].items[]` |

Every drop-in call runs on SpecStream's fast tier: $1 per 1,000 searches, 937 ms median over 6,548 live calls in the 7 days to December 1, 2026. SerpApi's Starter plan is $25 a month for 1,000 searches, the Brave Search API is $5 per 1,000 requests, and DataForSEO Live is $2 per 1,000 (their own pages, November 23, 2026).

## The one line

```diff
- BASE = "https://serpapi.com"
+ BASE = "https://api.specstream.ai/serpapi"
```

In SerpApi's official Python client: `client.BASE_DOMAIN = "https://api.specstream.ai/serpapi"`.

## Run the examples

Get a key under Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace). New accounts get $2 of free credit, which is 2,000 fast searches, with no card.

```bash
export SPECSTREAM_API_KEY=your_key

# Python 3.9+, standard library only: one provider, or all four side by side
python python/serp_dropin.py serpapi "best crm for startups"
python python/serp_dropin.py all "best crm for startups"

# Node 18+, no dependencies
node node/serpDropin.mjs serper "best crm for startups"
```

`python/serp_dropin.py` sends each provider's own request and reads each provider's own reply shape, so it is also a test that your parser keeps working after the move.

## Every API SpecStream answers

```bash
python python/list_dropins.py        # no key, nothing charged
python python/list_dropins.py serp   # SerpApi, Serper, Scale SERP, SerpWow, VALUE SERP, Zenserp, serpstack, Serply
```

It reads `GET https://api.specstream.ai/v1/search-dialects` live: 56 search APIs and 69 APIs in all on December 2, 2026, each with its base address and where the key goes. SearchApi, Scale SERP, VALUE SERP, SerpWow, Zenserp, Google Custom Search, Bing v7, Tavily, Exa and Firecrawl are among them.

## Prices

| | Price |
|---|---|
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast search (every drop-in call) | $1 per 1,000 |
| Extract API, page text as Markdown | $0.80 per 1,000 pages |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month and $49 of API credit |

## Links

* All drop-in APIs: [specstream.ai/migrate](https://specstream.ai/migrate)
* SpecStream vs SerpApi: [specstream.ai/vs/serpapi](https://specstream.ai/vs/serpapi)
* SpecStream vs Serper: [specstream.ai/vs/serper](https://specstream.ai/vs/serper)
* SpecStream vs Brave Search API: [specstream.ai/vs/brave-search-api](https://specstream.ai/vs/brave-search-api)
* Moving from DataForSEO: [specstream.ai/migrate/dataforseo](https://specstream.ai/migrate/dataforseo)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Compare and switch

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Scores and method on public benchmarks: [specstream.ai/benchmarks](https://specstream.ai/benchmarks)
* Live web search and page text inside Clay tables: [specstream.ai/integrations/clay](https://specstream.ai/integrations/clay)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
