"""SerpApi, Serper, Brave Search API and DataForSEO requests, answered by SpecStream. Standard library only.

Each function sends the provider's own request to SpecStream's drop-in address and returns the provider's
own JSON. Only the base address and the key change.

    SPECSTREAM_API_KEY=... python python/serp_dropin.py serpapi "best crm for startups"
    SPECSTREAM_API_KEY=... python python/serp_dropin.py all "best crm for startups"
"""

import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.specstream.ai"

# provider: (SpecStream base address, the address it replaces)
BASES = {
    "serpapi": (f"{API}/serpapi", "https://serpapi.com"),
    "serper": (f"{API}/serper", "https://google.serper.dev"),
    "brave": (API, "https://api.search.brave.com"),
    "dataforseo": (f"{API}/dataforseo", "https://api.dataforseo.com"),
}


def _call(url: str, headers: dict | None = None, body: object = None) -> dict:
    data = json.dumps(body).encode() if body is not None else None
    headers = {"Accept": "application/json", **(headers or {})}
    if data is not None:
        headers["Content-Type"] = "application/json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=30) as reply:
            return json.load(reply)
    except urllib.error.HTTPError as error:
        raise SystemExit(f"HTTP {error.code}: {error.read().decode()[:300]}") from None


def serpapi(q: str, key: str, num: int = 10, start: int = 0) -> dict:
    """SerpApi Google search: organic_results[].position, title, link, displayed_link, snippet."""
    params = urllib.parse.urlencode({"engine": "google", "q": q, "num": num, "start": start, "api_key": key})
    return _call(f"{BASES['serpapi'][0]}/search.json?{params}")


def serper(q: str, key: str, num: int = 10, page: int = 1) -> dict:
    """Serper search: organic[].title, link, snippet, position."""
    return _call(f"{BASES['serper'][0]}/search", {"X-API-KEY": key}, {"q": q, "num": num, "page": page})


def brave(q: str, key: str, count: int = 10, offset: int = 0) -> dict:
    """Brave Search API web search: web.results[].title, url, description."""
    params = urllib.parse.urlencode({"q": q, "count": count, "offset": offset})
    return _call(f"{BASES['brave'][0]}/res/v1/web/search?{params}", {"X-Subscription-Token": key})


def dataforseo(q: str, key: str, location_code: int = 2840, language_code: str = "en") -> dict:
    """DataForSEO Google organic live: tasks[].result[].items[]. The key is the Basic auth password, any login."""
    auth = base64.b64encode(f"login:{key}".encode()).decode()
    task = [{"keyword": q, "location_code": location_code, "language_code": language_code}]
    return _call(f"{BASES['dataforseo'][0]}/v3/serp/google/organic/live/regular", {"Authorization": f"Basic {auth}"}, task)


def organic(provider: str, reply: dict) -> list[tuple[str, str]]:
    """(title, url) of each organic result, read from the provider's own response shape."""
    if provider == "serpapi":
        return [(r.get("title", ""), r.get("link", "")) for r in reply.get("organic_results", [])]
    if provider == "serper":
        return [(r.get("title", ""), r.get("link", "")) for r in reply.get("organic", [])]
    if provider == "brave":
        return [(r.get("title", ""), r.get("url", "")) for r in (reply.get("web") or {}).get("results", [])]
    if provider == "dataforseo":
        items = [i for t in reply.get("tasks") or [] for res in t.get("result") or [] for i in res.get("items") or []]
        return [(i.get("title", ""), i.get("url", "")) for i in items if i.get("type") == "organic"]
    raise ValueError(provider)


CALLS = {"serpapi": serpapi, "serper": serper, "brave": brave, "dataforseo": dataforseo}

if __name__ == "__main__":
    provider = sys.argv[1] if len(sys.argv) > 1 else "all"
    query = " ".join(sys.argv[2:]) or "best crm for startups"
    key = os.environ["SPECSTREAM_API_KEY"]
    for name in CALLS if provider == "all" else [provider]:
        print(f"== {name} (was {BASES[name][1]})")
        for i, (title, url) in enumerate(organic(name, CALLS[name](query, key))[:5], 1):
            print(f"{i}. {title}\n   {url}")
        print()
