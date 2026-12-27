#!/usr/bin/env node
// Send one alert to a Nyria strategy webhook. Node 18+, no dependencies.
//
//   export NYRIA_WEBHOOK_URL=https://trades.nyria.io/webhooks/YOUR_STRATEGY_TOKEN
//   node send-alert.mjs AAPL OPEN LONG
//   node send-alert.mjs AAPL CLOSE LONG
//   node send-alert.mjs SPY buy
//
// The token in the URL is the only credential: keep it in the environment, not in code.
import { randomUUID } from "node:crypto";

export async function sendAlert(webhookUrl, payload) {
  const res = await fetch(webhookUrl, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
    signal: AbortSignal.timeout(10_000),
  });
  const text = await res.text();
  if (!res.ok) {
    // 429 carries Retry-After; 422 names the cause in userMessage.
    throw new Error(`HTTP ${res.status}: ${text.slice(0, 500)}`);
  }
  return text ? JSON.parse(text) : {};
}

export function buildPayload(ticker, action, direction) {
  const payload = { ticker, action };
  if (direction) payload.direction = direction;
  // A unique id makes a deliberate repeat (scaling in) a new alert, not a duplicate.
  payload.metadata = { message_id: randomUUID() };
  return payload;
}

async function main(argv) {
  const [ticker, action, direction] = argv;
  if (!ticker || !action) {
    console.log("usage: node send-alert.mjs TICKER ACTION [DIRECTION]");
    return 2;
  }
  const url = process.env.NYRIA_WEBHOOK_URL;
  if (!url) {
    console.error("Set NYRIA_WEBHOOK_URL first.");
    return 2;
  }
  const reply = await sendAlert(url, buildPayload(ticker, action, direction));
  console.log(JSON.stringify(reply, null, 2));
  // "processed" means handed to your bots; "rejected" and "duplicate" are normal answers.
  return ["processed", "duplicate", "rejected"].includes(reply.status) ? 0 : 1;
}

if (process.argv[1]?.endsWith("send-alert.mjs")) {
  main(process.argv.slice(2)).then(
    (code) => process.exit(code),
    (err) => { console.error(err.message); process.exit(1); },
  );
}
