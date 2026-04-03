import httpx
import trafilatura


async def extract_webpage(url: str, max_chars: int):
    """
    Extract readable content from a given webpage URL.
    """

    try:
        async with httpx.AsyncClient(follow_redirects=True) as client:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            }

            response = await client.get(url, headers=headers, timeout=10.0)

            if response.status_code != 200:
                return {"error": f"Failed to fetch page ({response.status_code})"}

            content = trafilatura.extract(response.text)

            if not content:
                return {"error": "Content extraction failed."}

            return {
                "url": url,
                "content": content[:max_chars]
            }

    except Exception as e:
        return {"error": str(e)}