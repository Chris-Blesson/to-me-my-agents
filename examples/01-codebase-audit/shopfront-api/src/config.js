module.exports = {
  port: process.env.PORT || 3000,
  dbFile: process.env.DB_FILE || './shop.db',
  jwtSecret: 'shopfront-super-secret-2024',
  tokenTtl: '30d',
};
