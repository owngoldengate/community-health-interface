"""Loads required environment variables for ETL scripts.

Reads from a .env file (via python-dotenv) and exposes them as module-level
constants. Raises a clear error at import time if any required variable is
missing.
"""

import os

from dotenv import load_dotenv

load_dotenv()

REQUIRED_VARS = ["SUPABASE_URL", "SUPABASE_KEY", "ANTHROPIC_API_KEY"]

_missing = [var for var in REQUIRED_VARS if not os.getenv(var)]
if _missing:
    raise EnvironmentError(
        f"Missing required environment variable(s): {', '.join(_missing)}. "
        "Copy .env.example to .env and fill in real values."
    )

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
