require('dotenv').config();
const express = require('express');
const connectDB = require('./config/db');
const taskRoutes = require('./routes/taskRoutes');
const { notFound, errorHandler } = require('./middleware/errorHandler');

const app = express();
app.disable('x-powered-by');
app.use(express.json({ limit: '100kb' }));
app.get('/health', (_req, res) => res.status(200).json({ status: 'ok' }));
app.use('/api/tasks', taskRoutes);
app.use(notFound);
app.use(errorHandler);

const port = Number(process.env.PORT) || 3000;
async function start() {
  await connectDB();
  const server = app.listen(port, () => console.log(`API listening on http://localhost:${port}`));
  const shutdown = async (signal) => { console.log(`${signal} received; closing server`); server.close(async () => { await require('mongoose').disconnect(); process.exit(0); }); };
  process.once('SIGINT', () => shutdown('SIGINT'));
  process.once('SIGTERM', () => shutdown('SIGTERM'));
}
if (require.main === module) start().catch(err => { console.error('Unable to start API:', err.message); process.exit(1); });
module.exports = app;
