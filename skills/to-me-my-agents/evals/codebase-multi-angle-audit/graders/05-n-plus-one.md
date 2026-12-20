---
type: llm
focus: trace
weight: 1
---

AUDIT.md identifies the N+1 pattern in src/routes/orders.js (one getProduct query per order item inside a loop) and suggests a batched query or join.
