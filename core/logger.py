"""
Saarthi AI V8
core/logger.py

Simple logging system for debugging and tracking AI behavior.
"""

import os
import datetime
from config.constants import LOGS_DIR, APP_NAME


class Logger:
    def __init__(self):
        self.log_file = LOGS_DIR / "saarthi.log"
        self._ensure_log_file()

    def _ensure_log_file(self):
        """Create log file if it does not exist."""
        os.makedirs(LOGS_DIR, exist_ok=True)

        if not os.path.exists(self.log_file):
            with open(self.log_file, "w", encoding="utf-8") as f:
                f.write(f"{APP_NAME} Log Started\n")
                f.write("=" * 50 + "\n")

    def _write(self, level, message):
        """Internal write method."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_entry = f"[{timestamp}] [{level}] {message}\n"

        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)

    # =========================
    # PUBLIC METHODS
    # =========================

    def info(self, message):
        self._write("INFO", message)

    def warning(self, message):
        self._write("WARNING", message)

    def error(self, message):
        self._write("ERROR", message)

    def debug(self, message):
        self._write("DEBUG", message)


# Singleton logger instance (used across project)
logger = Logger()