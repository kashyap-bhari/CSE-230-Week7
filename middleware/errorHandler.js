function notFound(req, res) {
  res.status(404).json({ error: `Route not found: ${req.method} ${req.originalUrl}` });
}

function errorHandler(err, req, res, _next) {
  console.error(err);
  if (err.type === 'entity.parse.failed') return res.status(400).json({ error: 'Request body contains invalid JSON' });
  if (err.name === 'ValidationError') return res.status(400).json({ error: 'Task validation failed', details: Object.values(err.errors).map(e => e.message) });
  if (err.name === 'CastError') return res.status(400).json({ error: 'Invalid value for a task field' });
  if (err.code === 11000) return res.status(409).json({ error: 'A task with those unique values already exists' });
  const status = Number.isInteger(err.status) && err.status >= 400 && err.status < 500 ? err.status : 500;
  res.status(status).json({ error: status === 500 ? 'Internal server error' : err.message });
}
module.exports = { notFound, errorHandler };
