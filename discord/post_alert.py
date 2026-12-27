#!/usr/bin/env python3
"""Post a trade call to a Discord channel in the two forms Nyria reads. Standard library only.

    export DISCORD_WEBHOOK_URL=<webhook of a channel your Nyria strategy reads>
    python post_alert.py text  "SPY long entry"
    python post_alert.py embed "SPY long entry" "Trigger: 20EMA cross"

Nyria reads the message text; with no text it reads the embed title, description and field
values, joined in that order. Free text takes the same shapes as plain-text alerts:
"SPY long entry", "Close short BTC", "AAPL 330C buy to open". Edits and deletes are not read.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request


def post(webhook_url: str, body: dict) -> None:
    req = urllib.request.Request(
        webhook_url,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "nyria-alert-examples"},
        method="POST",
    )
    urllib.request.urlopen(req, timeout=10).read()


def text_call(call: str) -> dict:
    return {"content": call}


def embed_call(title: str, description: str = "") -> dict:
    # No "content": a message with text is read as text and its embed is skipped.
    return {"embeds": [{"title": title, "description": description}]}


def main(argv: list[str]) -> int:
    if len(argv) < 3 or argv[1] not in ("text", "embed"):
        print(__doc__)
        return 2
    url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not url:
        print("Set DISCORD_WEBHOOK_URL first.", file=sys.stderr)
        return 2
    body = text_call(argv[2]) if argv[1] == "text" else embed_call(*argv[2:4])
    post(url, body)
    print("posted", json.dumps(body))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
