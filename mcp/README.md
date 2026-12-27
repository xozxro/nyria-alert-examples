# Nyria MCP examples

Nyria runs one MCP server per strategy at `https://api.nyria.io/mcp`. The strategy token is the credential.
Tools: `nyria_preview_alert`, `nyria_send_alert`, `nyria_order_status`, `nyria_recent_orders`, `nyria_positions`,
`nyria_list_bots`, `nyria_strategy_info`, `nyria_describe_states`.

`client.py` talks to it with the standard library:

```bash
export NYRIA_MCP_TOKEN=YOUR_STRATEGY_TOKEN
python client.py tools
python client.py preview "buy AAPL"
python client.py send "buy AAPL"
```

Add it to an AI client without code:

```bash
claude mcp add --transport http nyria https://api.nyria.io/mcp \
  --header "Authorization: Bearer $NYRIA_MCP_TOKEN"
```

Cursor (`mcp.json`):

```json
{
  "mcpServers": {
    "nyria": {
      "url": "https://api.nyria.io/mcp",
      "headers": { "Authorization": "Bearer ${env:NYRIA_MCP_TOKEN}" }
    }
  }
}
```

Test on a paper bot first: an alert sent to a strategy with live bots places real orders.
Docs: [Connect an AI agent to Nyria (MCP)](https://docs.nyria.io/alerts/mcp).
