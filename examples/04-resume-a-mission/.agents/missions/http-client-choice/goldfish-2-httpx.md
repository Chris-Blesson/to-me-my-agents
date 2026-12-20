## Answer
httpx is the strongest fit: one library with both sync and async clients, an API close to requests (low migration effort), optional HTTP/2, and built-in timeouts. In our internal benchmark, 50 concurrent calls with `httpx.AsyncClient` finished in 1.8 s.

## Findings
1. Sync `httpx.Client` and async `httpx.AsyncClient` share one API (httpx docs, checked 2026-12-18).
2. HTTP/2 via the optional `h2` extra (`pip install httpx[http2]`).
3. Fine-grained timeouts (`httpx.Timeout(connect=, read=, write=, pool=)`); retries only for connection failures via `transports`, so app-level retries need `tenacity` or similar.
4. Fully type-annotated.
5. Internal benchmark (our staging, 2026-12-18): 50 concurrent GETs via AsyncClient in 1.8 s; same calls via current requests code in 41 s.
6. Minor: still pre-1.0 versioning; pin a minor version.

## Confidence
High for features; medium for the benchmark (staging only, one run).

## Assumptions
- Assumed tenacity is acceptable as a small extra dependency.

## Could not determine
- Behaviour against the two partners that use mutual TLS.
