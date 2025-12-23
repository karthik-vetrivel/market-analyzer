import logging

def setup_logging():
    """
    Configure application-wide logging.
    """

    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        )
    )

    # Reduce noise from uvicorn access logs if needed
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
