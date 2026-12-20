# Decision: HTTP client for `fanout`

2026-12-20 · Status: proposed

## Recommendation

**Move `fanout` to `httpx` (`AsyncClient`), with `tenacity` for retries.** It meets the hard requirements (async, per-request timeouts, retries) and its API is the closest to our `requests` code. `aiohttp` is a sound runner-up with a better release record.

**Before committing to the migration, find out why the current run takes 41 s.** Our benchmark suggests the thread pool is not the whole cause (see [Performance](#performance-what-we-know)), so changing library may not be enough to get under 10 s.

## Comparison

| | requests (today) | **httpx (recommended)** | aiohttp |
|---|---|---|---|
| Async support | None; needs threads. **Fails the requirement** | Yes; sync and async clients share one API | Yes; async only |
| HTTP/2 | No | Optional: `httpx[http2]`, off by default | No; [request still open](https://github.com/aio-libs/aiohttp/issues/5999) |
| Timeouts | Per request; none by default | Per request: connect, read, write, pool; 5 s default. No total timeout | Per request: total, connect, socket connect, socket read; 300 s total by default |
| Retries | `urllib3` `Retry` on an adapter | Connection failures only; `tenacity` for the rest | No configurable policy; write a wrapper or middleware |
| Typing | Built in since 2.34.0 (our 2.32 needs `types-requests`) | Built in | Built in |
| Maintenance | 2.34.2, May 2026; mature | 0.29.0, Nov 2026; **pre-1.0, almost two years after 0.28.1** | 3.14.5, Oct 2026; six 3.14 releases since June |
| Migration effort | None | Low to medium | Medium: call sites and response handling change |

### Why httpx over aiohttp

- **Smaller change:** methods and responses look like `requests`, and `response.json()` stays a normal call.
- **HTTP/2 is available later**, though we have no evidence that we need it.

aiohttp wins on release cadence, has a built-in total timeout, and accepts a different client certificate per request. Choose it instead if httpx's slow stable releases are unacceptable to the team.

## Performance: what we know

| Run | Result | Source |
|---|---|---|
| Current code, p95 | 41 s | Mission brief |
| Current code, 50 GETs | 41 s | Staging, one run, 2026-12-18 |
| `httpx.AsyncClient`, same 50 GETs | 1.8 s | Staging, one run, 2026-12-18 |
| Current code, reusing one `Session` | 33 s (from 41 s) | Local, one run |

**These numbers don't fully add up.** If all 50 calls finish within 1.8 s, none takes longer than 1.8 s. Sixteen threads should then need at most about 7.3 s, not 41 s. Something else is probably slowing the current code, or the two runs weren't comparable. Candidates:

- a new `Session` per call (`fanout/client.py:22`), which accounts for some of it
- retries or backoff, a lock, or slow work between calls
- different partner behaviour or payloads between runs

**Async also can't beat the slowest partner.** One partner taking 12 s means a 12 s run, unless each partner has a deadline.

## Risks

| Risk | Mitigation |
|---|---|
| The real bottleneck survives the migration | Log time per partner first; repeat the benchmark several times, alternating old and new code |
| A slow partner breaks the 10 s target | 8 s deadline per partner, **including retries**; report that partner as failed |
| httpx is pre-1.0 and stable releases are rare | Pin `httpx>=0.29,<0.30`; keep all HTTP code in one module so it can be replaced |
| The two mutual TLS partners are untested | Test them first. httpx's `cert=` is deprecated; use an `ssl.SSLContext` |
| Partners see 50 simultaneous calls instead of 16 | Check rate limits; add an `asyncio.Semaphore` if several calls go to one host |
| Retrying a write could duplicate it | Retry only calls that are safe to repeat |

## Migration notes

1. **Measure:** log per-partner time in the current code and reuse sessions (one per thread). This is worth having whatever we choose.
2. **Test the two mutual TLS partners** with httpx.
3. **Move the HTTP layer** to the sketch below and replace the `ThreadPoolExecutor`.
4. **Run old and new side by side** on staging, then release behind a flag. Accept when p95 is under 10 s.
5. **Remove** `requests` and its type stubs.

### What changes from requests

| requests | httpx |
|---|---|
| `Session()` | One shared `AsyncClient` for the whole run |
| Follows redirects | **Doesn't by default**; set `follow_redirects=True` |
| No default timeout | 5 s default |
| `cert=(crt, key)` per request | One client per certificate: `ctx.load_cert_chain(crt, key)`, then `verify=ctx` |
| `data=b"..."` for a raw body | `content=b"..."` |
| `params` with `None` values are dropped | Not dropped; remove them yourself |
| `proxies=` | `proxy=` or `mounts=` on the client |
| `requests.RequestException` | `httpx.HTTPError`, plus `TimeoutError` from our deadline |
| `responses` / `requests-mock` in tests | `httpx.MockTransport` or RESPX |

### Sketch

For GETs and other calls that are safe to repeat. The timeout values are starting points.

```python
import asyncio

import httpx
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_random_exponential

TIMEOUT = httpx.Timeout(5.0, connect=2.0)
PARTNER_DEADLINE = 8.0  # seconds, including retries
RETRY_STATUS = {429, 502, 503, 504}


def is_transient(exc: BaseException) -> bool:
    if isinstance(exc, httpx.HTTPStatusError):
        return exc.response.status_code in RETRY_STATUS
    return isinstance(exc, httpx.TransportError)


@retry(
    retry=retry_if_exception(is_transient),
    stop=stop_after_attempt(3),
    wait=wait_random_exponential(multiplier=0.2, max=1),
    reraise=True,
)
async def get(client: httpx.AsyncClient, url: str) -> httpx.Response:
    response = await client.get(url)
    response.raise_for_status()
    return response


async def call_partner(client: httpx.AsyncClient, url: str) -> httpx.Response:
    async with asyncio.timeout(PARTNER_DEADLINE):
        return await get(client, url)


async def run(urls: list[str]) -> list[httpx.Response | BaseException]:
    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=True) as client:
        return await asyncio.gather(
            *(call_partner(client, url) for url in urls), return_exceptions=True
        )
```

Tested on Python 3.13 against a local server, not on 3.12 or against real partners. Fifty 1 s calls took 1.1 s; 16 `requests` threads took 4.1 s. Retries worked, a 404 was not retried, and a hung partner was cut off at 8 s.

## Not verified

- The `fanout` source wasn't available, so the `client.py:22` finding and all 41 s, 33 s and 1.8 s figures come from earlier notes.
- Partner rate limits, mutual TLS behaviour and HTTP/2 support are unknown.

## Sources

Checked 2026-12-20:

- **httpx:** [PyPI](https://pypi.org/project/httpx/), [changelog](https://github.com/encode/httpx/blob/master/CHANGELOG.md), [requests compatibility](https://www.python-httpx.org/compatibility/), [timeouts](https://www.python-httpx.org/advanced/timeouts/), [retries](https://www.python-httpx.org/advanced/transports/), [SSL](https://www.python-httpx.org/advanced/ssl/)
- **requests:** [PyPI](https://pypi.org/project/requests/), [release history](https://github.com/psf/requests/blob/main/HISTORY.md)
- **aiohttp:** [PyPI](https://pypi.org/project/aiohttp/), [changelog](https://docs.aiohttp.org/en/stable/changes.html), [client reference](https://docs.aiohttp.org/en/stable/client_reference.html), [advanced client usage](https://docs.aiohttp.org/en/stable/client_advanced.html)

HTTP/2 and retry details for `requests` come from the 2026-12-18 notes and were not rechecked.
