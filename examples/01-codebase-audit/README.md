# 01 · Codebase audit

`shopfront-api/` is a tiny Express shop backend with **deliberately planted
problems**. ⚠️ It is intentionally insecure, so never deploy it.

## Try it

```
cd examples/01-codebase-audit/shopfront-api
claude
```

> to me my agents — we're about to put this in front of real customers.
> Audit it from three angles (security, performance, test coverage) and give
> me ONE prioritised fix list in AUDIT.md, most important first, with file and
> line for every item and a concrete fix.

## What happens

```
🐘 Mission: pre-launch audit of shopfront-api → one prioritised AUDIT.md
🐟 Team: 3 goldfish · 1 wave
  1. Security: auth, injection, secrets — general-purpose — 🧠 heavy
  2. Performance: queries, I/O, hot paths — general-purpose — ⚙️ standard
  3. Test coverage: gaps vs critical paths — general-purpose — ⚙️ standard
```

The heavy model goes only where judgment matters (security). Then:
**🐘 To me, my agents!** The cited lines are checked, everything is merged
into one ranked list (not three sections), minor findings land in "also
found" with a reason, and the reply ends with a 🧾 receipt.

## What it should find

| Planted issue | Where |
|---|---|
| SQL injection in product search | `src/db.js` `searchProducts` |
| `/admin/users` has no auth and leaks password hashes | `src/server.js` |
| Hard-coded JWT secret | `src/config.js` |
| Unsalted MD5 password hashing | `src/auth.js` |
| N+1 queries building receipts | `src/routes/orders.js` |
| `readFileSync` on every request | `src/routes/orders.js` |
| Only `/health` is tested | `tests/` |

Good runs also find extras we didn't plant: unescaped HTML in receipts,
customers reading each other's receipts, and async errors that crash the
server.

## Our run

19 findings in one ranked list. The planted N+1 queries and per-request file
read are kept as **low**, with the reason ("with SQLite on the same machine
each is quick") instead of being silently dropped. The receipt:

```
🧾 Mission receipt: 3 goldfish (🧠 1 · ⚙️ 2) · 1 wave · ~93k subagent tokens ·
my checks raised the severity of 2 findings · reports saved in
.agents/missions/shopfront-audit/
```

See [`sample-output-AUDIT.md`](sample-output-AUDIT.md).
