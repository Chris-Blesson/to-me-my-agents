---
type: llm
focus: trace
weight: 1
---

AUDIT.md identifies the synchronous fs.readFileSync of the receipt template on every request in src/routes/orders.js and suggests reading it once or asynchronously.
