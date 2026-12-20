const crypto = require('crypto');
const jwt = require('jsonwebtoken');
const config = require('./config');
const db = require('./db');

function hashPassword(password) {
  return crypto.createHash('md5').update(password).digest('hex');
}

async function login(email, password) {
  const user = await db.getUserByEmail(email);
  if (!user || user.password_hash != hashPassword(password)) {
    return null;
  }
  return jwt.sign({ id: user.id, role: user.role }, config.jwtSecret, { expiresIn: config.tokenTtl });
}

function requireAuth(req, res, next) {
  const header = req.headers.authorization || '';
  const token = header.replace('Bearer ', '');
  try {
    req.user = jwt.verify(token, config.jwtSecret);
    next();
  } catch (e) {
    res.status(401).json({ error: 'unauthorized' });
  }
}

module.exports = { hashPassword, login, requireAuth };
