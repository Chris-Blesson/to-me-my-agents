## Answer
requests is synchronous only. It can't meet the <10 s target without threads, and our 16-thread pool is already the bottleneck (p95 41 s). Keep it only if we refuse to touch async.

## Findings
1. No native async API; concurrency requires threads or processes (requests docs, checked 2026-12-18).
2. No HTTP/2 support.
3. Timeouts are per-request (`timeout=`); retries need `urllib3.util.Retry` mounted on an `HTTPAdapter`.
4. Typing: relies on the separate `types-requests` stub package.
5. Mature and stable; slow release cadence by design.
6. Minor: our code builds a new `Session` per call in `fanout/client.py:22`, which throws away connection pooling — fixing that alone cut a local test run from 41 s to 33 s.

## Confidence
High.

## Assumptions
- Assumed the 50 partner APIs are HTTP/1.1-compatible.

## Could not determine
- Whether any partner API rate-limits per connection.
