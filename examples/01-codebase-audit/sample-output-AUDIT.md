# shopfront-api: pre-launch audit

**Verdict: do not launch yet.** Without an account, anyone can download every user's email and password hash, or take the server down with a single request. Items 1–8 should block launch. They are small changes to a small codebase.

**How to read this**
- The list is in priority order and merges the security, performance and test reviews.
- **Reproduced** means it was demonstrated against a scratch copy of your code. **By reading** means it follows from the code but wasn't run.
- There is no schema in the folder, so the scratch database used guessed tables. Check table and column names, especially `orders.user_id`, before using the SQL.
- The code changes for items 1–6, 8, 9, 13 and 16–19 were applied together in a scratch copy and worked there, as did the test setup in item 7. The fixes for items 10, 15 and 21 have not been run. Nothing in your source has been changed.

| # | Severity | Angle | Problem | Where |
|---|---|---|---|---|
| 1 | Critical | Security | User list and password hashes are public | `src/server.js:23` |
| 2 | Critical | Security, performance | SQL injection in product search | `src/db.js:19` |
| 3 | Critical | Security, reliability | One bad request kills the server | `src/server.js:12` |
| 4 | High | Security | Login-token secret is in the source | `src/config.js:4` |
| 5 | High | Security | Any customer can read any receipt | `src/routes/orders.js:10` |
| 6 | High | Security | Passwords stored as unsalted MD5 | `src/auth.js:7` |
| 7 | High | Tests | Only `/health` is tested | `tests/health.test.js:4` |
| 8 | High | Security | Unlimited login attempts | `src/server.js:17` |
| 9 | Medium | Security, correctness | Product names go into receipts unescaped | `src/routes/orders.js:19` |
| 10 | Medium | Correctness | Receipts use today's price and float maths | `src/routes/orders.js:14` |
| 11 | Medium | Security | Tokens last 30 days and can't be revoked | `src/config.js:5` |
| 12 | Medium | Security, reliability | No lockfile or Node version; vulnerable dependency | `package.json:6` |
| 13 | Medium | Reliability | Wrong start folder means an empty database | `src/config.js:3` |
| 14 | Medium | Performance | Indexes unconfirmed | `src/db.js:27` |
| 15 | Medium | Reliability | No request or error logging | `src/server.js:8` |
| 16 | Medium | Reliability | Unclean shutdown; health check ignores the database | `src/server.js:31` |
| 17 | Medium | Tests | No coverage threshold or CI | `package.json:5` |
| 18 | Low | Performance | One product query per receipt line | `src/routes/orders.js:12` |
| 19 | Low | Performance | Template read from disk on every receipt | `src/routes/orders.js:16` |
| 20 | Low | Security | Missing HTTP hardening | `src/server.js:7` |
| 21 | Low | Performance | Admin user list has no paging | `src/db.js:35` |
| 22 | Low | Security | Token algorithm not pinned | `src/auth.js:22` |

---

## Fix before launch

### 1. Critical: the user list and password hashes are public
**Where:** `src/server.js:23-26`, `src/db.js:35`

`GET /admin/users` has no login or role check, and the query selects `password_hash`. **Reproduced:** a request with no token returned every email, role and hash.

**Fix:** remove `password_hash` from the SELECT at `src/db.js:35`, add this to `src/auth.js` and export it:

```js
const requireAdmin = (req, res, next) =>
  req.user.role === 'admin' ? next() : res.status(403).json({ error: 'forbidden' });
```

Then in `src/server.js` (`wrap` comes from item 3):

```js
app.get('/admin/users', auth.requireAuth, auth.requireAdmin, wrap(async (req, res) => {
  res.json(await db.listUsers());
}));
```

If this server has ever been reachable from outside with real users, treat the hashes as leaked and force password resets.

### 2. Critical: SQL injection in product search
**Where:** `src/db.js:19`, reached from `src/server.js:13`

The search term is pasted into the SQL. **Reproduced:** a `UNION SELECT` in `q` returned emails and password hashes, so fixing item 1 alone doesn't stop the leak. The same line also returns the whole catalogue when `q` is empty.

**Fix:** bind the value, name the columns and cap the results:

```js
async function searchProducts(term) {
  const like = '%' + term.replace(/[\\%_]/g, '\\$&') + '%';
  return all(
    "SELECT id, name, price FROM products WHERE name LIKE ? ESCAPE '\\' ORDER BY name LIMIT 50",
    [like]
  );
}
```

This still scans the product table, because a leading `%` can't use an index. That is fine for a small catalogue; consider SQLite FTS5 if it reaches tens of thousands of products.

### 3. Critical: one bad request kills the server for everyone
**Where:** `src/server.js:12-26`, `src/routes/orders.js:9-22`, `src/auth.js:12`

Express 4 doesn't catch errors from `async` handlers, and Node 15+ exits on them. **Reproduced**, each of these stopped the process:

| Request | Needs | Fails at |
|---|---|---|
| `/products/search?q=men's` (an ordinary search) | Nothing | `src/db.js:19` |
| `/products/search?q[toString]=x` | Nothing | `src/db.js:19` |
| `POST /login` with a registered email and no password | A known email | `src/auth.js:7` |
| A receipt whose product has been deleted | Any account | `src/routes/orders.js:14` |

Item 2 alone doesn't fix the second row; the type check below does.

**Fix:** create `src/wrap.js` and wrap all four async handlers:

```js
module.exports = (fn) => (req, res, next) => fn(req, res, next).catch(next);
```

Validate input at the top of the search and login handlers:

```js
// search
const { q } = req.query;
if (typeof q !== 'string' || q.length < 2 || q.length > 100) {
  return res.status(400).json({ error: 'q must be 2-100 characters' });
}

// login
const { email, password } = req.body || {};
if (typeof email !== 'string' || typeof password !== 'string' || password.length > 1024) {
  return res.status(400).json({ error: 'email and password required' });
}
```

Add an error handler after every route in `src/server.js`:

```js
app.use((err, req, res, next) => {
  if (res.headersSent) return next(err);
  const status = err.status || 500;
  if (status >= 500) console.error(err);
  res.status(status).json({ error: status >= 500 ? 'internal error' : 'bad request' });
});
```

Also run the app under something that restarts it (systemd, pm2 or a container restart policy). Note that an empty `q` now returns 400; if your storefront uses it to list all products, add a paged `/products` route.

### 4. High: the login-token secret is in the source code
**Where:** `src/config.js:4`

Anyone who has seen this file can sign a token for any user or role. **Reproduced:** a forged token was accepted. Once item 1 is fixed, this is the way around it.

**Fix:**

```js
const jwtSecret = process.env.JWT_SECRET;
if (!jwtSecret || jwtSecret.length < 32) throw new Error('JWT_SECRET must be set (32+ chars)');
```

Export that value instead of the string. Generate a **new** secret with `openssl rand -hex 32`; don't reuse the old one. Everyone will have to log in again once.

### 5. High: any customer can read any receipt
**Where:** `src/routes/orders.js:9-10`

The route checks that you're logged in, not that the order is yours. **Reproduced:** customer 1 opened customer 2's receipt by changing the number in the URL. An order that doesn't exist also returns a 200 with a 0.00 receipt.

**Fix:** add to `src/db.js` and export it:

```js
async function getOwnedOrder(id, userId) {
  return get('SELECT id FROM orders WHERE id = ? AND user_id = ?', [id, userId]);
}
```

At the top of the handler:

```js
const order = await db.getOwnedOrder(req.params.id, req.user.id);
if (!order) return res.status(404).json({ error: 'order not found' });
```

This needs an owner column on orders. Nothing in this code refers to one, so confirm it exists.

### 6. High: passwords are stored as unsalted MD5
**Where:** `src/auth.js:6-8`, `src/auth.js:12`

MD5 is fast to guess, and identical passwords get identical hashes. Items 1 and 2 hand those hashes out. **By reading.**

**Fix:** use Node's built-in async `scrypt`, with a one-time conversion so that nobody is locked out:

```js
const { promisify } = require('util');
const scrypt = promisify(crypto.scrypt);
const md5 = (p) => crypto.createHash('md5').update(p).digest('hex');

async function hashPassword(password, scheme = 'scrypt') {
  const salt = crypto.randomBytes(16).toString('hex');
  const key = await scrypt(password, salt, 64);
  return [scheme, salt, key.toString('hex')].join(':');
}

async function verifyPassword(password, stored) {
  const [scheme, salt, hex] = stored.split(':');
  const input = scheme === 'md5+scrypt' ? md5(password) : password;
  return crypto.timingSafeEqual(await scrypt(input, salt, 64), Buffer.from(hex, 'hex'));
}

// Unknown emails do the same work, so timing doesn't reveal who has an account.
const dummyHash = hashPassword('unused');

// in login(), replacing the MD5 comparison:
const ok = await verifyPassword(password, user ? user.password_hash : await dummyHash);
if (!user || !ok) return null;
```

**Convert existing rows:** back up the database and stop the app. For each user whose hash contains no `:`, store `await hashPassword(oldMd5, 'md5+scrypt')`. Deploy the new code at the same time.

**Also update signup:** `hashPassword` is now async and returns a different format. Whatever creates users isn't in this folder, and it must change too.

### 7. High: nothing that matters is tested
**Where:** `tests/health.test.js:4` is the only test. Untested: `src/auth.js:6-27`, `src/db.js:18-36`, `src/server.js:12-26`, `src/routes/orders.js:9-22`

**Reproduced:** 46% of lines are covered, but mostly because loading a file counts. The only route handler exercised is `/health`, and branch coverage in `src/auth.js` is 0%.

**Fix:** write these alongside items 1–6. Every bold case fails on today's code.

| File | Cases |
|---|---|
| `tests/admin.test.js` | **No token → 401**; **customer → 403**; **admin → 200 with no `password_hash`** |
| `tests/products.test.js` | `mug` finds the mug; **`men's` → 200**; **`q[toString]=x` → 400**; **`UNION SELECT` text → no rows** |
| `tests/login.test.js` | Correct → 200 and token; wrong password → 401; unknown email → 401; **missing password → 400** |
| `tests/auth.test.js` | Missing, garbage, expired and wrongly signed tokens → 401; valid token sets `req.user` |
| `tests/orders.test.js` | Owner → correct total; **another customer → 404**; **unknown order → 404**; **deleted product → 500 and server still up**; **`<script>` in a name is escaped**; **`$&` in a name prints literally** |

This setup works with the current `src/db.js`. Set the environment **before** requiring the app:

```js
process.env.JWT_SECRET = 'test-secret-that-is-at-least-32-chars';
process.env.DB_FILE = ':memory:';
const app = require('../src/server');
const db = require('../src/db');

beforeAll(async () => {
  // one statement per call
  await db.all('CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price REAL)');
  await db.all("INSERT INTO products VALUES (1, 'Mug', 12.5)");
});
```

Add the same two environment lines to `tests/health.test.js`. It currently opens the real `./shop.db`, and it will fail once item 4 requires a secret. Commit the real schema as `schema.sql` so tests don't rely on guessed tables. If item 13 is applied, let `:memory:` through unchanged.

### 8. High: unlimited login attempts
**Where:** `src/server.js:17`

Nothing slows down password guessing, and after item 6 each attempt also costs real CPU. **By reading.**

**Fix:** `npm install express-rate-limit`, then:

```js
const { rateLimit } = require('express-rate-limit');
app.post('/login', rateLimit({ windowMs: 15 * 60 * 1000, limit: 10 }), wrap(async (req, res) => { /* … */ }));
```

Behind a proxy or load balancer, set `app.set('trust proxy', 1)` to match your setup, or all customers will share one limit. Counts are kept in memory per process, so use a shared store if you run several. A per-email limit is a good follow-up.

---

## Fix around launch

### 9. Medium: product names go into receipts unescaped
**Where:** `src/routes/orders.js:18-20`, `src/templates/receipt.html:1`

**Reproduced:** a product called `<script>alert(1)</script>` came out as a live script tag, and `Cost $& deal` printed as `Cost {{lines}} deal`. It is medium because no route here lets a customer set product names. If suppliers or customers can, move it up to the launch blockers.

**Fix:** escape values and fill both placeholders in one pass:

```js
const esc = (v) => String(v).replace(/[&<>"']/g, (c) => '&#' + c.charCodeAt(0) + ';');

const rows = lines.map((l) =>
  `<tr><td>${esc(l.name)}</td><td>${esc(l.qty)}</td><td>${esc(l.price)}</td></tr>`).join('');
const values = { lines: rows, total: total.toFixed(2) };
const html = template.replace(/{{(lines|total)}}/g, (_, key) => values[key]);
```

### 10. Medium: receipts use today's price, and float maths
**Where:** `src/routes/orders.js:14`, `src/routes/orders.js:17`

The price comes from the product, not the order, so changing a price changes old receipts. **By reading.** Totals also use floating point. **Reproduced:** one item at 1.005 totals 1.00.

**Fix:** store `unit_price_cents INTEGER` on `order_items` when the order is placed. Total that, and divide by 100 only for display. If the table already has a purchase price, use it. Old orders can only be backfilled from current prices unless you have payment records.

### 11. Medium: tokens last 30 days and can't be revoked
**Where:** `src/config.js:5`, `src/auth.js:15`

A stolen token, or a demoted admin's role, keeps working for up to a month. **By reading.**

**Fix:** set `tokenTtl: '1h'`. Customers will then log in more often, so add refresh tokens if that hurts. For admin routes, read the role from the database on each request instead of trusting the token.

### 12. Medium: no lockfile or Node version, and a vulnerable dependency
**Where:** `package.json:6`

Every install can pick different versions. **Reproduced:** `npm audit --omit=dev` reports 10 issues, 1 of them critical, all through `sqlite3` 5's install tooling (`tar`, `node-gyp`). That code runs when installing, not when serving requests, so the practical risk is lower than "critical" sounds.

**Fix:** use Node 22 or newer and add `"engines": { "node": ">=22" }`. Run `npm install sqlite3@^6.0.1`, then `npm audit fix`. Commit `package-lock.json` and deploy with `npm ci`. The scratch tests passed on sqlite3 6.0.1, which left one `tar` advisory that npm says `npm audit fix` resolves. That test ran on Node 18, which sqlite3 6 doesn't officially support, so re-run the tests on your chosen version.

### 13. Medium: starting in the wrong folder gives you an empty database
**Where:** `src/config.js:3`, `src/db.js:4`

`./shop.db` depends on the folder you start from, and SQLite creates a missing file silently. **Reproduced:** with a new file, `/health` says OK and the first search crashes the server. There is also no wait on a locked database, which will matter once something writes while customers read.

**Fix:** in `src/config.js`, use an absolute path:

```js
const path = require('path');
const file = process.env.DB_FILE || path.join(__dirname, '..', 'shop.db');
// dbFile: file === ':memory:' ? file : path.resolve(file)
```

In `src/db.js`, refuse to create a missing database and set sensible options:

```js
const db = new sqlite3.Database(config.dbFile, sqlite3.OPEN_READWRITE, (err) => {
  if (err) { console.error('cannot open database', err); process.exit(1); }
});
db.configure('busyTimeout', 5000);
db.run('PRAGMA journal_mode = WAL');
```

### 14. Medium: confirm the indexes exist
**Where:** `src/db.js:27`, `src/db.js:31`

Without an index, each receipt scans every order line ever sold, and each login scans every user. **Reproduced** on the guessed schema for order lines: a full scan became an index lookup. Your real database may already have these.

**Fix:** check with `.schema`, then add what's missing:

```sql
CREATE INDEX IF NOT EXISTS idx_order_items_order ON order_items(order_id);
CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email ON users(email);
```

The second fails if duplicate emails exist; clean those up first.

### 15. Medium: no request or error logging
**Where:** `src/server.js:8` (no logging middleware), `src/server.js:31` (the only log line)

You would hear about failures from customers. **By reading.**

**Fix:** `npm install pino-http` and add `app.use(require('pino-http')({ redact: ['req.headers.authorization'] }))` before the routes. The error handler in item 3 logs failures. Alert on restarts and 500s.

### 16. Medium: unclean shutdown, and a health check that ignores the database
**Where:** `src/server.js:10`, `src/server.js:30-32`

Deploys cut off requests in progress, and `/health` says OK when the database is unusable. **By reading** for shutdown; the health check was **reproduced** in item 13.

**Fix:**

```js
app.get('/ready', wrap(async (req, res) => {
  await db.get('SELECT 1 FROM products LIMIT 1');
  res.json({ ok: true });
}));

// inside the require.main block
const server = app.listen(config.port);
process.on('SIGTERM', () => server.close(() => process.exit(0)));
```

Point your load balancer or uptime monitor at `/ready`.

### 17. Medium: no coverage threshold or CI
**Where:** `package.json:5`

Even good tests don't help if nobody has to run them. **By reading.**

**Fix:** add `"test:ci": "jest --coverage --coverageThreshold='{\"global\":{\"lines\":80,\"branches\":70}}'"`, and have CI run `npm ci && npm run test:ci` on every change. Turn it on after item 7, or it will fail straight away.

---

## Worth doing, not urgent

### 18. Low: one product query per receipt line
**Where:** `src/routes/orders.js:12-15`

Ten items means eleven queries. With SQLite on the same machine each is quick, so this is low at small-shop scale.

**Fix:** use one query, and check for a deleted product:

```js
// src/db.js
async function getReceiptLines(orderId) {
  return all(`SELECT p.name, p.price, oi.qty FROM order_items oi
              LEFT JOIN products p ON p.id = oi.product_id WHERE oi.order_id = ?`, [orderId]);
}
// src/routes/orders.js
if (lines.some((l) => l.price == null)) throw new Error(`order ${order.id} has a missing product`);
```

### 19. Low: the template is read from disk on every receipt
**Where:** `src/routes/orders.js:16`

It briefly blocks all other requests for a file that never changes.

**Fix:** move the `readFileSync` line above the route, as a module-level `const template`.

### 20. Low: missing HTTP hardening
**Where:** `src/server.js:7-8`

Responses advertise `X-Powered-By: Express`, and bad JSON returns a stack trace with server file paths. **Reproduced.**

**Fix:** `npm install helmet`, add `app.use(helmet())`, use `express.json({ limit: '10kb' })`, and send `Cache-Control: no-store` on receipts and login. Set `NODE_ENV=production`. Item 3's error handler removes the stack trace.

### 21. Low: the admin user list has no paging
**Where:** `src/db.js:35`

It returns every user in one response, which only matters once you have thousands.

**Fix:** `SELECT id, email, role FROM users WHERE id > ? ORDER BY id LIMIT 100`, passing the last id seen.

### 22. Low: the token algorithm isn't pinned
**Where:** `src/auth.js:22`

Not exploitable with the current library; this guards against future changes.

**Fix:** `jwt.verify(token, config.jwtSecret, { algorithms: ['HS256'] })`.

---

## Not checked
- **Your real database:** columns, indexes, size, and whether orders have an owner.
- **Code outside this folder:** signup, checkout, and whatever edits products.
- **Deployment:** HTTPS, proxy, backups, automatic restarts and the production Node version. Confirm HTTPS and tested database backups before launch.
- **Load:** no load test was run, so performance rankings are judgment, not measurements.
- **History:** whether the secret or user list has already been exposed.
