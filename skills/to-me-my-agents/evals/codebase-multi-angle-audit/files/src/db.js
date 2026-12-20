const sqlite3 = require('sqlite3');
const config = require('./config');

const db = new sqlite3.Database(config.dbFile);

function all(sql, params = []) {
  return new Promise((resolve, reject) =>
    db.all(sql, params, (err, rows) => (err ? reject(err) : resolve(rows)))
  );
}

function get(sql, params = []) {
  return new Promise((resolve, reject) =>
    db.get(sql, params, (err, row) => (err ? reject(err) : resolve(row)))
  );
}

async function searchProducts(term) {
  return all("SELECT * FROM products WHERE name LIKE '%" + term + "%'");
}

async function getProduct(id) {
  return get('SELECT * FROM products WHERE id = ?', [id]);
}

async function getOrderItems(orderId) {
  return all('SELECT * FROM order_items WHERE order_id = ?', [orderId]);
}

async function getUserByEmail(email) {
  return get('SELECT * FROM users WHERE email = ?', [email]);
}

async function listUsers() {
  return all('SELECT id, email, password_hash, role FROM users');
}

module.exports = { all, get, searchProducts, getProduct, getOrderItems, getUserByEmail, listUsers };
