const fs = require('fs');
const path = require('path');
const express = require('express');
const db = require('../db');
const { requireAuth } = require('../auth');

const router = express.Router();

router.get('/:id/receipt', requireAuth, async (req, res) => {
  const items = await db.getOrderItems(req.params.id);
  const lines = [];
  for (const item of items) {
    const product = await db.getProduct(item.product_id);
    lines.push({ name: product.name, qty: item.qty, price: product.price });
  }
  const template = fs.readFileSync(path.join(__dirname, '..', 'templates', 'receipt.html'), 'utf8');
  const total = lines.reduce((sum, l) => sum + l.qty * l.price, 0);
  const html = template
    .replace('{{lines}}', lines.map((l) => `<tr><td>${l.name}</td><td>${l.qty}</td><td>${l.price}</td></tr>`).join(''))
    .replace('{{total}}', total.toFixed(2));
  res.type('html').send(html);
});

module.exports = router;
