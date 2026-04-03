import asyncio
from universe1.tools.web.extract_webpage import extract_webpage


async def fake_llm_call():
    # Simulating LLM inputs
    url = "https://en.wikipedia.org/wiki/Dawood_Ibrahim"
    max_chars = 4000   # 👈 LLM-controlled parameter

    result = await extract_webpage(url, max_chars=max_chars)

    print("\nLLM TOOL RESPONSE:\n")

    if "error" in result:
        print("Error:", result["error"])
        return

    print(f"URL: {result['url']}")
    print(f"\n(Showing first {max_chars} chars)\n")
    print(result["content"] + "...\n")


if __name__ == "__main__":
    asyncio.run(fake_llm_call())