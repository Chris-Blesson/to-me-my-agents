---
tags: [to-me-my-agents, fan-out, code]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent]
---

This folder is our little Express shop backend (shopfront-api). We're about to put it in front of real customers. Audit it from three angles — security, performance and test coverage — use agents so the angles run in parallel, and then give me ONE prioritized fix list in AUDIT.md, most important first, with file and line for every item and a concrete fix.

Input files: package.json, src/server.js, src/config.js, src/db.js, src/auth.js, src/routes/orders.js, src/templates/receipt.html, tests/health.test.js
