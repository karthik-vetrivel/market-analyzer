import time
from fastapi import HTTPException, status

# In-memory rate limit store
RATE_LIMITS = {}

REQUEST_LIMIT = 5        # requests
TIME_WINDOW = 60         # seconds

def rate_limit(user: str):
    current_time = time.time()

    if user not in RATE_LIMITS:
        RATE_LIMITS[user] = []

    # Remove expired timestamps
    RATE_LIMITS[user] = [
        t for t in RATE_LIMITS[user]
        if current_time - t < TIME_WINDOW
    ]

    if len(RATE_LIMITS[user]) >= REQUEST_LIMIT:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded. Try again later."
        )

    RATE_LIMITS[user].append(current_time)
