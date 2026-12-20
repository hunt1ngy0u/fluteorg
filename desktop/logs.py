"""
Logging and error IDs (CLAUDE.md sections 6 and 10).

Never log user text or database contents: IDs and counts only.
"""

import logging
import logging.handlers
import traceback
import uuid
from pathlib import Path

_LOG_NAME = "fluteorg.log"


def setup_logging(logs_dir):
    "Rotating file log in the data folder."
    Path(logs_dir).mkdir(parents=True, exist_ok=True)
    root = logging.getLogger()
    root.setLevel(logging.INFO)
    target = str(Path(logs_dir) / _LOG_NAME)
    for handler in root.handlers:
        if getattr(handler, "baseFilename", None) == str(Path(target).resolve()):
            return
    handler = logging.handlers.RotatingFileHandler(
        target, maxBytes=1_000_000, backupCount=5, encoding="utf-8"
    )
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
    )
    root.addHandler(handler)
    logging.getLogger("waitress.queue").setLevel(logging.ERROR)
    logging.getLogger("natto").setLevel(logging.CRITICAL)


def new_error_id():
    "Short ID the user can report."
    return uuid.uuid4().hex[:8].upper()


def log_exception(exc, error_id=None):
    "Write the full traceback to the log and return the error ID."
    error_id = error_id or new_error_id()
    text = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
    logging.getLogger("fluteorg").error("Error %s\n%s", error_id, text)
    return error_id
