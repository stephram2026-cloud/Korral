import logging
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

# Technical logger
app_logger = logging.getLogger("app")
app_logger.setLevel(logging.INFO)

app_handler = logging.FileHandler("logs/app.log")
app_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
)

app_logger.addHandler(app_handler)

# Buyer audit Logger
audit_logger = logging.getLogger("audit")
audit_logger.setLevel(logging.INFO)

audit_handler = logging.FileHandler("logs/audit.log")
audit_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s | %(message)s"
    )
)

audit_logger.addHandler(app_handler)

