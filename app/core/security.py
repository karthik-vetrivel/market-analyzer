from fastapi import Header, HTTPException, status
from typing import Optional

# In-memory API keys (normally stored securely)
VALID_API_KEYS = {
    "demo-key-123": "interviewer",
    "test-key-456": "developer"
}

def authenticate(api_key: Optional[str] = Header(None)):
    """
    Dependency that validates API key.
    """
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API key missing"
        )

    if api_key not in VALID_API_KEYS:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API key"
        )

    return VALID_API_KEYS[api_key]  # return user identity
