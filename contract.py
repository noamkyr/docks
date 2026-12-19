"""Asks the city whether it accepts our stations: python contract.py, with its key in CITY_KEY.

The city's real service is on the internet. Here this file answers in its place, and knows the key by its
SHA-256 hash alone."""

import hashlib
import os
import re
import sys

from docks import stations

KNOWN = "f534f54358faff1402430c46d24411bd89dec2e391e09cc7ee4a2fdae5e4951c"


def refused(key: str) -> str:
    """Why the city refuses; empty when it accepts."""
    if hashlib.sha256(key.encode()).hexdigest() != KNOWN:
        return f"unknown key, of {len(key)} characters"
    for name, station in stations().items():
        if not re.fullmatch(r"[a-z-]+", name):
            return f"the id {name!r} may hold only small letters and dashes"
        if not 4 <= station["docks"] <= 60:
            return f"{name} must have between 4 and 60 docks"
    return ""


why = refused(os.environ.get("CITY_KEY", "").strip())
if why:
    sys.exit(f"the city refuses: {why}")
print(f"the city accepts our {len(stations())} stations")
