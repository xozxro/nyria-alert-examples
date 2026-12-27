#!/usr/bin/env python3
"""Send one alert to a Nyria strategy webhook. Standard library only.

    export NYRIA_WEBHOOK_URL=https://trades.nyria.io/webhooks/YOUR_STRATEGY_TOKEN
    python send_alert.py AAPL OPEN LONG
    python send_alert.py AAPL CLOSE LONG
    python send_alert.py SPY buy

The token in the URL is the only credential: keep it in the environment, not in code.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
import uuid


def send_alert(webhook_url: str, payload: dict) -> dict:
    """POST one JSON alert. Returns the parsed reply; raises on a non-2xx status."""
    req = urllib.request.Request(
        webhook_url,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as err:
        # 429 carries Retry-After; 422 names the cause in userMessage.
        body = err.read().decode(errors="replace")[:500]
        raise RuntimeError(f"HTTP {err.code}: {body}") from None


def build_payload(ticker: str, action: str, direction: str | None = None) -> dict:
    payload = {"ticker": ticker, "action": action}
    if direction:
        payload["direction"] = direction
    # A unique id makes a deliberate repeat (scaling in) a new alert, not a duplicate.
    payload["metadata"] = {"message_id": uuid.uuid4().hex}
    return payload


def main(argv: list[str]) -> int:
    if len(argv) not in (3, 4):
        print(__doc__)
        return 2
    url = os.environ.get("NYRIA_WEBHOOK_URL")
    if not url:
        print("Set NYRIA_WEBHOOK_URL first.", file=sys.stderr)
        return 2
    reply = send_alert(url, build_payload(*argv[1:]))
    status = reply.get("status")
    print(json.dumps(reply, indent=2))
    # "processed" means handed to your bots; the fill shows in the strategy's Logs tab.
    # "rejected" and "duplicate" are normal answers, not transport errors.
    return 0 if status in ("processed", "duplicate", "rejected") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
