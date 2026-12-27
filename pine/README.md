# Pine v6 strategy with a Nyria alert message

`nyria_sma_cross.pine` opens a long when a 9 SMA crosses above a 21 SMA and closes it on the cross back.
The two `alert_message` strings are the JSON Nyria reads:

```json
{"action":"OPEN","instrument":"SPY","direction":"LONG"}
{"action":"CLOSE","instrument":"SPY","direction":"LONG"}
```

Before you trust a chart alert, post the same two bodies to a paper strategy:

```bash
python ../python/send_alert.py SPY OPEN LONG
python ../python/send_alert.py SPY CLOSE LONG
```

Docs: [Pine Script alert message cookbook](https://docs.nyria.io/guides/pine-alert-message-cookbook), [Pine v5 and v6 alert messages](https://docs.nyria.io/guides/pine-v5-v6-alert-messages).
