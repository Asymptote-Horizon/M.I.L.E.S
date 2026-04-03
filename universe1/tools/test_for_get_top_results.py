import asyncio

from ddgs import results
from universe1.tools.web.get_top_results import get_top_results


async def fake_llm_call():
    # Simulating what an LLM would pass
    query = "latest AI news 2026"
    max_results = 3

    results = await get_top_results(query, max_results)

    print("\nLLM received results:\n")

    for i, r in enumerate(results, 1):
        print(f"{i}. {r['title']}")
        print(f"   URL: {r['url']}")
        print(f"   Snippet: {r['snippet']}\n")


if __name__ == "__main__":
    asyncio.run(fake_llm_call())