const users = [
  { id: 1, name: 'Asha' },
  { id: 2, name: 'Ravi' },
];

function getUser(id) {
  return users.find((u) => u.id === id) || null;
}

module.exports = { getUser };
