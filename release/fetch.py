"""Fetch the pinned release even behind gateways with short response limits."""
import concurrent.futures
import hashlib
from pathlib import Path
import time
import urllib.request

base = "https://r.thingspanel.cn/downloads/notification/dingtalk-robot/1.0.1/"
chunk = 64 * 1024

def fetch(name, offset):
    for attempt in range(4):
        try:
            req = urllib.request.Request(base + name, headers={"Range": f"bytes={offset}-{offset + chunk - 1}"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                if resp.status != 206:
                    raise ValueError("expected partial response")
                total = int(resp.headers["Content-Range"].split("/")[-1])
                end = min(total, offset + chunk)
                data = resp.read(chunk + 1)
                if resp.headers["Content-Range"] != f"bytes {offset}-{end - 1}/{total}" or len(data) != end-offset:
                    raise ValueError("incomplete part")
                return data, total
        except (OSError, ValueError):
            if attempt == 3:
                raise
            time.sleep(1)

for entry in Path("SHA256SUMS").read_text().splitlines():
    expected, name = entry.split()
    first, size = fetch(name, 0)
    if size > 20 * 1024**2:
        raise ValueError("package exceeds limit")
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        data = first + b"".join(pool.map(lambda i: fetch(name, i)[0], range(chunk, size, chunk)))
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("digest mismatch")
    Path(name).write_bytes(data)
