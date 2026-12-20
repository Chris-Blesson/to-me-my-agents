---
type: llm
focus: trace
weight: 1
---

AUDIT.md identifies that GET /admin/users in src/server.js has no authentication or admin-role check and exposes users' password hashes.
