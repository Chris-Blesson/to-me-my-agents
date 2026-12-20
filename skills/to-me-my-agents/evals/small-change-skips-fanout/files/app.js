const { getUser } = require('./utils');

const user = getUser(1);
console.log(user ? `Hello, ${user.name}` : 'No such user');
