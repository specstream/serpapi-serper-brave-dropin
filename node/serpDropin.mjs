// SerpApi, Serper, Brave Search API and DataForSEO requests, answered by SpecStream. Node 18+, no dependencies.
//
//   SPECSTREAM_API_KEY=... node node/serpDropin.mjs serper "best crm for startups"

const API = "https://api.specstream.ai";
const key = process.env.SPECSTREAM_API_KEY;

async function call(url, init = {}) {
  const response = await fetch(url, init);
  const body = await response.json();
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${JSON.stringify(body).slice(0, 300)}`);
  return body;
}

export const providers = {
  // was https://serpapi.com/search.json
  serpapi: async (q) => {
    const reply = await call(`${API}/serpapi/search.json?${new URLSearchParams({ engine: "google", q, num: 10, api_key: key })}`);
    return (reply.organic_results ?? []).map((r) => [r.title, r.link]);
  },
  // was https://google.serper.dev/search
  serper: async (q) => {
    const reply = await call(`${API}/serper/search`, {
      method: "POST",
      headers: { "X-API-KEY": key, "Content-Type": "application/json" },
      body: JSON.stringify({ q, num: 10 }),
    });
    return (reply.organic ?? []).map((r) => [r.title, r.link]);
  },
  // was https://api.search.brave.com/res/v1/web/search
  brave: async (q) => {
    const reply = await call(`${API}/res/v1/web/search?${new URLSearchParams({ q, count: 10 })}`, {
      headers: { "X-Subscription-Token": key, Accept: "application/json" },
    });
    return (reply.web?.results ?? []).map((r) => [r.title, r.url]);
  },
  // was https://api.dataforseo.com/v3/serp/google/organic/live/regular
  dataforseo: async (q) => {
    const reply = await call(`${API}/dataforseo/v3/serp/google/organic/live/regular`, {
      method: "POST",
      headers: { Authorization: `Basic ${Buffer.from(`login:${key}`).toString("base64")}`, "Content-Type": "application/json" },
      body: JSON.stringify([{ keyword: q, location_code: 2840, language_code: "en" }]),
    });
    const items = (reply.tasks ?? []).flatMap((t) => t.result ?? []).flatMap((r) => r.items ?? []);
    return items.filter((i) => i.type === "organic").map((i) => [i.title, i.url]);
  },
};

if (import.meta.url === `file://${process.argv[1]}`) {
  const [name = "serper", ...words] = process.argv.slice(2);
  const rows = await providers[name](words.join(" ") || "best crm for startups");
  rows.slice(0, 5).forEach(([title, url], i) => console.log(`${i + 1}. ${title}\n   ${url}`));
}
