# JavaScript webhook example

`send-alert.mjs` posts one JSON alert to a Nyria strategy webhook. Node 18+, no dependencies.

```bash
export NYRIA_WEBHOOK_URL=https://trades.nyria.io/webhooks/YOUR_STRATEGY_TOKEN
node send-alert.mjs AAPL OPEN LONG
node send-alert.mjs AAPL CLOSE LONG
```

Import it in your own service:

```js
import { sendAlert, buildPayload } from "./send-alert.mjs";

const reply = await sendAlert(process.env.NYRIA_WEBHOOK_URL, buildPayload("AAPL", "OPEN", "LONG"));
console.log(reply.status); // processed, rejected or duplicate
```

Docs: [Send alerts from your own bot](https://docs.nyria.io/alerts/custom-webhook).
