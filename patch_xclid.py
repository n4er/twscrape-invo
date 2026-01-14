"""
Patch for twscrape to bypass script parsing by using hardcoded XClientTransactionId values.
This bypasses the Cloudflare blocking issue when initializing XClIdGen.
"""

import base64
import hashlib
import math
import random
import time


class XClIdGenHardcoded:
    """Hardcoded version of XClIdGen that doesn't need to parse Twitter's scripts"""
    
    def __init__(self):
        # These are example values - they may need to be updated periodically
        # In practice, Twitter's x-client-transaction-id algorithm uses these patterns
        # but the exact values change occasionally
        self.vk_bytes = [
            120, 62, 184, 195, 15, 44, 141, 253, 53, 36, 192, 216,
            219, 162, 112, 77, 253, 216, 185, 91, 95, 41, 112, 35,
            207, 89, 198, 247, 146, 155, 172, 90
        ]
        self.anim_key = "ff00001010101000"  # Example value
    
    def calc(self, method: str, path: str) -> str:
        ts = math.floor((time.time() * 1000 - 1682924400 * 1000) / 1000)
        ts_bytes = [(ts >> (i * 8)) & 0xFF for i in range(4)]

        dkw, drn = "obfiowerehiring", 3
        pld = f"{method.upper()}!{path}!{ts}{dkw}{self.anim_key}"
        pld = list(hashlib.sha256(pld.encode()).digest())
        pld = [*self.vk_bytes, *ts_bytes, *pld[:16], drn]

        num = random.randint(0, 255)
        pld = bytearray([num, *[x ^ num for x in pld]])
        out = base64.b64encode(pld).decode("utf-8").strip("=")
        return out


# Patch the XClIdGenStore class in queue_client.py
import sys
import os

# Add the twscrape directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'twscrape'))

# Import after adding to path
from twscrape import queue_client

# Replace the get method with our hardcoded version
_original_get = queue_client.XClIdGenStore.get

async def patched_get(cls, username: str, fresh=False):
    """Patched version that returns hardcoded XClIdGen without fetching scripts"""
    if username not in cls.items or fresh:
        # Use our hardcoded version instead of fetching from Twitter
        cls.items[username] = XClIdGenHardcoded()
    return cls.items[username]

# Apply the patch
queue_client.XClIdGenStore.get = classmethod(patched_get)

print("✓ Patched XClIdGenStore to use hardcoded values (bypassing script parsing)")
