from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from app.api.analyze import router as analyze_router
from app.core.logging import setup_logging
from app.utils.exceptions import global_exception_handler

# Setup logging BEFORE app starts
setup_logging()

app = FastAPI(
    title="Market Analyzer API",
    version="1.0.0"
)

# Register routes
app.include_router(analyze_router)

# Register global exception handler
app.add_exception_handler(Exception, global_exception_handler)

@app.get("/")
async def health_check():
    return {"status": "ok"}
