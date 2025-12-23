from typing import Dict


def build_markdown_report(
    sector: str,
    ai_insights: Dict[str, str]
) -> str:
    """
    Builds a structured Markdown report from AI insights.
    """

    markdown = f"""
# 📊 Market Analysis Report: {sector.title()} Sector

---

## 🧠 Market Overview
{ai_insights.get("overview", "N/A")}

---

## 📈 Trade Opportunities
{ai_insights.get("opportunities", "N/A")}

---

## ⚠️ Key Risks
{ai_insights.get("risks", "N/A")}

---

## 🔮 Short-Term Outlook
{ai_insights.get("outlook", "N/A")}

---

### 📌 Disclaimer
This report is generated using automated analysis and should not be considered financial advice.
"""

    return markdown.strip()
