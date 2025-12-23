import uuid
import time

# In-memory session store
SESSIONS = {}

def get_or_create_session(user: str) -> dict:
    """
    Creates or retrieves a session for a user.
    """
    if user not in SESSIONS:
        SESSIONS[user] = {
            "session_id": str(uuid.uuid4()),
            "request_count": 0,
            "created_at": time.time(),
            "last_access": time.time()
        }

    # Update session metadata
    SESSIONS[user]["request_count"] += 1
    SESSIONS[user]["last_access"] = time.time()

    return SESSIONS[user]
