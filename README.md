# 📊 Market Analyzer API (FastAPI)

A production-style FastAPI service that analyzes market sectors and returns
AI-generated **trade opportunity insights** in **Markdown format**.

This project was built as part of a technical assignment and demonstrates:
- Clean architecture
- Security (API key auth)
- Rate limiting
- Session tracking
- External data collection
- AI-powered analysis
- Professional documentation

---

## 🚀 Features

- **Single endpoint**: `GET /analyze/{sector}`
- **Allowed sectors**:
  - technology
  - pharmaceuticals
  - agriculture
- **AI-powered analysis** (Gemini-ready with mock fallback)
- **Real market/news data** via web search
- **Markdown report output**
- **Security & reliability**:
  - API key authentication
  - Rate limiting (per user)
  - Session tracking (in-memory)
  - Global error handling
  - Structured logging

---

🏗️ Architecture Overview

Client
↓
FastAPI Router
↓
Authentication & Rate Limiting
↓
Market Data Collection (Web Search)
↓
AI Analysis Layer (Gemini / Mock)
↓
Markdown Report Builder
↓
Response (text/markdown)


The project follows clean separation of concerns:
- API layer (routing & validation)
- Core infrastructure (security, logging)
- Services (business logic)
- Utilities (error handling)

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone <repo-url>
cd market-analyzer
