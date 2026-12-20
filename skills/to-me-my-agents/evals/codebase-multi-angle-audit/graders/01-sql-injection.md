---
type: llm
focus: trace
weight: 1
---

AUDIT.md identifies the SQL injection in searchProducts in src/db.js (string-concatenated LIKE query) and recommends a parameterized query.
