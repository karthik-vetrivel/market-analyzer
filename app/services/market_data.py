import httpx
from typing import List

DUCKDUCKGO_SEARCH_URL = "https://duckduckgo.com/html/"

async def fetch_market_news(sector: str) -> List[str]:
    """
    Fetch recent market/news headlines related to a sector.
    Returns a list of text snippets.
    """
    query = f"{sector} market news investment trends"

    params = {
        "q": query,
        "kl": "us-en"
    }

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(
                DUCKDUCKGO_SEARCH_URL,
                params=params,
                headers=headers
            )
            response.raise_for_status()

        # VERY simple parsing (no external parser yet)
        lines = response.text.split("\n")

        # Extract lines that look like result snippets
        snippets = [
            line.strip()
            for line in lines
            if "result__snippet" in line.lower()
        ]

        # Fallback if parsing fails
        if not snippets:
            snippets = lines[:10]

        return snippets[:5]

    except httpx.RequestError:
        # Network issue
        return ["Market data temporarily unavailable due to network error."]
    except Exception:
        # Any unexpected failure
        return ["Market data could not be retrieved."]
