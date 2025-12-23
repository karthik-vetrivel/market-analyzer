import logging
from fastapi import APIRouter, Depends, Response
from app.core.security import authenticate
from app.core.rate_limiter import rate_limit
from app.core.session import get_or_create_session
from app.services.market_data import fetch_market_news
from app.services.ai_analyzer import analyze_market_with_ai
from app.services.report_builder import build_markdown_report
from app.models.request import AllowedSector

router = APIRouter(prefix="/analyze", tags=["Analysis"])
logger = logging.getLogger(__name__)

@router.get("/{sector}", response_class=Response)
async def analyze_sector(
    sector: AllowedSector,
    user: str = Depends(authenticate)
):
    logger.info(f"Analyze request received | user={user} | sector={sector}")

    rate_limit(user)
    get_or_create_session(user)

    market_news = await fetch_market_news(sector)
    ai_insights = await analyze_market_with_ai(sector, market_news)

    markdown_report = build_markdown_report(sector, ai_insights)

    return Response(
        content=markdown_report,
        media_type="text/markdown"
    )
