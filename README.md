# Nyria alert examples

Small, complete examples that turn an alert into a broker order through [Nyria](https://nyria.io): a webhook from Python and from JavaScript, a Pine Script v6 strategy with its alert message, a Discord call in the right form, and an MCP client.
Each one was run once against a Nyria Paper bot and filled. MIT licensed.

| Example | Folder | What it does |
|---|---|---|
| Python webhook | [`python/`](python) | POST an alert JSON with the standard library |
| JavaScript webhook | [`javascript/`](javascript) | Same in Node 18+, no dependencies |
| Pine Script v6 | [`pine/`](pine) | SMA cross strategy whose `alert_message` is the JSON Nyria reads |
| Discord | [`discord/`](discord) | Post a call as text or as an embed |
| MCP client | [`mcp/`](mcp) | Preview, send and check an order over MCP |

## Run one

You need a Nyria strategy with a bot. Paper trading is free (Nyria Paper), so start there.
In the strategy's Integration tab, copy the webhook URL. The token after `/webhooks/` is the only credential, so keep it in the environment:

```bash
export NYRIA_WEBHOOK_URL=https://trades.nyria.io/webhooks/YOUR_STRATEGY_TOKEN
python python/send_alert.py AAPL OPEN LONG    # buy
python python/send_alert.py AAPL CLOSE LONG   # sell
node javascript/send-alert.mjs AAPL OPEN LONG
```

A reply of `"status": "processed"` means Nyria handed the alert to your bots. The fill shows on the strategy's Logs tab.
`rejected` and `duplicate` are normal answers: no position to close, or the same body sent twice. A unique `metadata.message_id` makes a deliberate repeat a new alert.

Copy `.env.example` to `.env` for your own tooling. `.env` is ignored by git; never commit a token or a webhook URL.

## The alert JSON

| Shape | Body |
|---|---|
| Buy or sell | `{"ticker": "SPY", "action": "buy"}` |
| Open or close | `{"ticker": "SPY", "action": "OPEN", "direction": "LONG"}` |
| Limit entry | `{"ticker": "SPY", "action": "OPEN", "direction": "LONG", "order_type": "limit", "price": 700.5}` |
| Flatten | `{"action": "FLATTEN", "ticker": "SPY"}` |

The bot's budget sets the size, so an alert carries no quantity. Every field is listed in [Alert message JSON fields](https://docs.nyria.io/alerts/message-json-fields).

## Docs

- [Send alerts from your own bot](https://docs.nyria.io/alerts/custom-webhook)
- [Pine Script alert message cookbook](https://docs.nyria.io/guides/pine-alert-message-cookbook)
- [Trade alerts from a Discord server you run](https://docs.nyria.io/alerts/discord)
- [Connect an AI agent (MCP)](https://docs.nyria.io/alerts/mcp)
- [Test a webhook with curl or Postman](https://docs.nyria.io/alerts/test-webhook-curl-postman)

Trading carries risk. Test on paper first: an alert sent to a strategy with live bots places real orders.
