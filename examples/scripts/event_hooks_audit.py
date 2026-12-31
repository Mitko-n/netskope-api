"""Read-only example demonstrating safe `event_hooks=` audit logging with NetskopeClient.

Logs only HTTP method, URL path, status code, and monotonic latency. Authorization
headers, query tokens, and response bodies are intentionally never logged.
"""

from __future__ import annotations

import logging
import time

import httpx
from utils_api import find_credentials_file

from netskope_api import NetskopeClient
from netskope_api.endpoints import Policy

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
logger = logging.getLogger("netskope.audit")


def on_request(request: httpx.Request) -> None:
    """Record monotonic request start time and log method + path."""
    request.extensions["start_time"] = time.monotonic()
    logger.info("HTTP -> %s %s", request.method, request.url.path)


def on_response(response: httpx.Response) -> None:
    """Log method, path, status code, and elapsed duration without reading the body."""
    started = response.request.extensions.get("start_time")
    elapsed = f" ({time.monotonic() - started:.3f}s)" if isinstance(started, float) else ""
    logger.info(
        "HTTP <- %s %s [%d]%s",
        response.request.method,
        response.request.url.path,
        response.status_code,
        elapsed,
    )


def main() -> None:
    """Fetch URL lists while emitting request/response audit logs."""
    config_path = find_credentials_file(start_dir=__file__)
    hooks = {"request": [on_request], "response": [on_response]}
    with NetskopeClient(config_path=config_path, event_hooks=hooks) as client:
        url_lists = client.get(Policy.URLLIST)
        count = len(url_lists) if isinstance(url_lists, list) else 0
        print(f"Retrieved {count} URL list(s).")


if __name__ == "__main__":
    main()
