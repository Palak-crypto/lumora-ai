import os
from tavily import TavilyClient

def search(queries, time_range, sources, limit):
    """Adds real Tavily results to `sources`, keyed by URL. Returns error strings."""
    client, errors = TavilyClient(api_key=os.environ["TAVILY_API_KEY"]), []
    for query in queries:
        for topic in ("general", "news"):  # only news results carry publish dates
            try:
                kw = {"time_range": time_range} if time_range != "all" else {}
                res = client.search(query[:380], topic=topic, max_results=limit, **kw)
                for r in res.get("results", []):
                    url = r.get("url", "")
                    if url.startswith("http") and url not in sources and len(sources) < 24:
                        sources[url] = {"title": r.get("title") or url, "url": url,
                                        "date": r.get("published_date") or "date not listed",
                                        "text": (r.get("content") or "")[:700]}
            except Exception as e:
                errors.append(str(e)[:200])
    return errors
