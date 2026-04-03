import asyncio
from ddgs import DDGS


async def get_top_results(query: str, max_results: int = 5):
    def fetch():
        with DDGS() as ddgs:
            return list(ddgs.text(query, max_results=max_results))

    results = await asyncio.to_thread(fetch)

    # Clean output for LLM/tool usage
    return [
        {
            "title": r.get("title"),
            "url": r.get("href"),
            "snippet": r.get("body"),
        }
        for r in results
    ]