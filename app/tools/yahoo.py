"""Shared lazy import for Yahoo Finance's HTTP backend."""

import os
import sys


def load_yfinance():
    """Keep the pandas import off startup and use the Windows DNS resolver."""
    if sys.platform == "win32":
        # curl-cffi can time out resolving Yahoo hosts on Windows. yfinance
        # reads this option at import and uses requests when it is enabled.
        os.environ.setdefault("YF_DISABLE_CURL_CFFI", "1")
    import yfinance

    return yfinance
