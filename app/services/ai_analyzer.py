import os
import logging
from typing import List, Dict

from google import genai

logger = logging.getLogger(__name__)

# Read Gemini API key securely from environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Create Gemini client ONLY if key exists
client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None


async def analyze_market_with_ai(
    sector: str,
    market_news: List[str]
) -> Dict[str, str]:
    """
    Uses Gemini AI when available, otherwise falls back to mock analysis.
    """

    if client:
        logger.info("Using Gemini AI for market analysis")
        return await _analyze_with_gemini(sector, market_news)

    logger.info("Using mock AI analysis (Gemini key not found)")
    return _mock_analysis(sector)


# ---------------- MOCK FALLBACK ----------------

def _mock_analysis(sector: str) -> Dict[str, str]:
    return {
        "overview": f"The {sector} sector is showing mixed signals.",
        "opportunities": f"Selective opportunities exist in the {sector} sector.",
        "risks": f"Key risks include regulation and volatility in {sector}.",
        "outlook": f"The short-term outlook for {sector} is cautiously optimistic."
    }


# ---------------- REAL GEMINI ----------------

async def _analyze_with_gemini(
    sector: str,
    market_news: List[str]
) -> Dict[str, str]:
    """
    Calls Gemini using the new google.genai SDK.
    """

    try:
        prompt = f"""
You are a professional financial market analyst.

Sector: {sector}

Recent market news:
{chr(10).join(market_news)}

Respond STRICTLY in this format:

Market Overview:
<text>

Trade Opportunities:
<text>

Key Risks:
<text>

Short-Term Outlook:
<text>
"""

        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )

        return _parse_gemini_response(response.text)

    except Exception as exc:
        logger.error("Gemini AI failed, falling back to mock", exc_info=True)
        return _mock_analysis(sector)


# ---------------- PARSER ----------------

def _parse_gemini_response(text: str) -> Dict[str, str]:
    sections = {
        "overview": "",
        "opportunities": "",
        "risks": "",
        "outlook": ""
    }

    current = None

    for line in text.splitlines():
        line = line.strip()

        if line.lower().startswith("market overview"):
            current = "overview"
        elif line.lower().startswith("trade opportunities"):
            current = "opportunities"
        elif line.lower().startswith("key risks"):
            current = "risks"
        elif line.lower().startswith("short-term outlook"):
            current = "outlook"
        elif current and line:
            sections[current] += line + " "

    return sections
