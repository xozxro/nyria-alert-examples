# Python webhook example

`send_alert.py` posts one JSON alert to a Nyria strategy webhook. Standard library only, Python 3.8+.

```bash
export NYRIA_WEBHOOK_URL=https://trades.nyria.io/webhooks/YOUR_STRATEGY_TOKEN
python send_alert.py AAPL OPEN LONG
python send_alert.py AAPL CLOSE LONG
```

Import it in your own bot:

```python
import os
from send_alert import send_alert, build_payload

reply = send_alert(os.environ["NYRIA_WEBHOOK_URL"], build_payload("AAPL", "OPEN", "LONG"))
print(reply["status"])  # processed, rejected or duplicate
```

Status codes: 200 with `processed`, `rejected` or `duplicate`; 400, 404, 413 and 422 mean fix the request; 429 means wait as long as `Retry-After` says; 503 is temporary, send again.
Docs: [Send alerts from your own bot](https://docs.nyria.io/alerts/custom-webhook).
