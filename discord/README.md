# Discord calls Nyria can trade

Add the Nyria bot to a server you run, pick the channel in a Discord strategy, and every call posted there becomes an order.
`post_alert.py` posts a call in either form through a channel webhook:

| Form | Posts | Read as |
|---|---|---|
| text | `SPY long entry` | long entry on SPY |
| embed | title `SPY long entry`, description `Trigger: 20EMA cross` | long entry on SPY |

Other shapes Nyria reads as text: `Close short BTC`, `AAPL 330C buy to open`, `sold SPY 705C`.
It does not read edits, deletes, threads, DMs, forwards or text inside images.
Test the format on the strategy's Alert format card (Check format) before you deploy a bot, and start on a paper bot.

Docs: [Trade alerts from a Discord server you run](https://docs.nyria.io/alerts/discord).
