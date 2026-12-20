const express = require('express');
const config = require('./config');
const db = require('./db');
const auth = require('./auth');
const orders = require('./routes/orders');

const app = express();
app.use(express.json());

app.get('/health', (req, res) => res.json({ ok: true }));

app.get('/products/search', async (req, res) => {
  const rows = await db.searchProducts(req.query.q || '');
  res.json(rows);
});

app.post('/login', async (req, res) => {
  const token = await auth.login(req.body.email, req.body.password);
  if (!token) return res.status(401).json({ error: 'invalid credentials' });
  res.json({ token });
});

app.get('/admin/users', async (req, res) => {
  const users = await db.listUsers();
  res.json(users);
});

app.use('/orders', orders);

if (require.main === module) {
  app.listen(config.port, () => console.log(`shopfront listening on ${config.port}`));
}

module.exports = app;
