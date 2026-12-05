"""Check that Yahoo Finance stays lazy and uses the expected HTTP backend."""

import os
import subprocess
import sys

option = "YF_DISABLE_CURL_CFFI"

for consumer in ("app.tools.market_data", "app.discovery"):
    for override, expect_curl in ((None, sys.platform != "win32"), ("0", True), ("1", False)):
        env = os.environ.copy()
        env.pop(option, None)
        if override is not None:
            env[option] = override
        probe = f"""
import sys
from importlib import import_module

consumer = import_module({consumer!r})
assert "yfinance" not in sys.modules, "yfinance was imported eagerly"
consumer._yf()
from yfinance._http import HAS_CURL_CFFI
assert HAS_CURL_CFFI is {expect_curl!r}, "unexpected Yahoo Finance HTTP backend"
"""
        subprocess.run([sys.executable, "-c", probe], env=env, check=True)

print("Yahoo Finance backend and lazy import checks passed")
