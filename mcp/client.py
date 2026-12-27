#!/usr/bin/env python3
"""Minimal MCP client for a Nyria strategy. Standard library only.

    export NYRIA_MCP_TOKEN=YOUR_STRATEGY_TOKEN
    python client.py tools                      # list the tools (no token needed)
    python client.py info                       # strategy, bots, open positions
    python client.py preview "buy AAPL"         # how Nyria reads it; places nothing
    python client.py send "buy AAPL"            # sends it, then prints each bot's order status

The endpoint is https://api.nyria.io/mcp over streamable HTTP; the strategy token goes in
an Authorization: Bearer header. Limits: 6 alerts a minute per strategy, 30 requests a minute per token.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.request

ENDPOINT = "https://api.nyria.io/mcp"


class NyriaMcp:
    def __init__(self, token: str | None = None):
        self.token = token
        self._id = 0

    def _post(self, method: str, params: dict | None = None) -> dict:
        self._id += 1
        body = {"jsonrpc": "2.0", "id": self._id, "method": method}
        if params is not None:
            body["params"] = params
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        req = urllib.request.Request(ENDPOINT, json.dumps(body).encode(), headers, method="POST")
        with urllib.request.urlopen(req, timeout=40) as resp:
            raw = resp.read().decode()
        # A server may answer with one JSON object or one server-sent event.
        if raw.lstrip().startswith(("event:", "data:")):
            raw = "".join(l[5:].strip() for l in raw.splitlines() if l.startswith("data:"))
        reply = json.loads(raw)
        if "error" in reply:
            raise RuntimeError(reply["error"].get("message", reply["error"]))
        return reply["result"]

    def initialize(self) -> dict:
        return self._post("initialize", {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "nyria-alert-examples", "version": "1.0"},
        })

    def list_tools(self) -> list[dict]:
        return self._post("tools/list", {})["tools"]

    def call(self, name: str, **arguments) -> str:
        result = self._post("tools/call", {"name": name, "arguments": arguments})
        text = "\n".join(c.get("text", "") for c in result.get("content", []))
        if result.get("isError"):
            raise RuntimeError(text)
        return text


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else ""
    token = os.environ.get("NYRIA_MCP_TOKEN")
    if cmd == "tools":
        for tool in NyriaMcp().list_tools():
            print(f"{tool['name']}: {tool['description'].split('. ')[0]}")
        return 0
    if cmd not in ("info", "preview", "send") or (cmd != "info" and len(argv) < 3):
        print(__doc__)
        return 2
    if not token:
        print("Set NYRIA_MCP_TOKEN first.", file=sys.stderr)
        return 2
    client = NyriaMcp(token)
    client.initialize()
    if cmd == "info":
        for tool in ("nyria_strategy_info", "nyria_list_bots", "nyria_positions"):
            print(client.call(tool))
        return 0
    message = argv[2]
    if cmd == "preview":
        print(client.call("nyria_preview_alert", message=message))
        return 0
    reply = client.call("nyria_send_alert", message=message)
    print(reply)
    order_id = re.search(r"order_id:?\s*([0-9a-f-]{36})", reply)
    if order_id:
        time.sleep(3)  # a paper market order fills within a second or two
        print(client.call("nyria_order_status", order_id=order_id.group(1)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
