const mongoose = require('mongoose');
const Task = require('../models/Task');

const editableFields = ['title', 'description', 'isCompleted', 'dueDate'];
function validateId(id) { return mongoose.isValidObjectId(id); }
function pickEditable(body) { return Object.fromEntries(Object.entries(body || {}).filter(([key]) => editableFields.includes(key))); }

async function createTask(req, res) {
  const task = await Task.create(pickEditable(req.body));
  res.location(`/api/tasks/${task.id}`).status(201).json(task);
}

async function getAllTasks(req, res) {
  const filter = {};
  if (req.query.completed !== undefined) {
    if (!['true', 'false'].includes(req.query.completed)) return res.status(400).json({ error: 'completed must be either true or false' });
    filter.isCompleted = req.query.completed === 'true';
  }
  const tasks = await Task.find(filter).sort({ createdAt: -1 });
  res.status(200).json(tasks);
}

async function getTask(req, res) {
  if (!validateId(req.params.id)) return res.status(400).json({ error: 'Task id must be a valid MongoDB ObjectId' });
  const task = await Task.findById(req.params.id);
  if (!task) return res.status(404).json({ error: 'Task not found' });
  res.status(200).json(task);
}

async function updateTask(req, res) {
  if (!validateId(req.params.id)) return res.status(400).json({ error: 'Task id must be a valid MongoDB ObjectId' });
  const updates = pickEditable(req.body);
  if (Object.keys(updates).length === 0) return res.status(400).json({ error: 'Provide at least one editable field: title, description, isCompleted, or dueDate' });
  const task = await Task.findByIdAndUpdate(req.params.id, updates, { returnDocument: 'after', runValidators: true, context: 'query' });
  if (!task) return res.status(404).json({ error: 'Task not found' });
  res.status(200).json(task);
}

async function deleteTask(req, res) {
  if (!validateId(req.params.id)) return res.status(400).json({ error: 'Task id must be a valid MongoDB ObjectId' });
  const task = await Task.findByIdAndDelete(req.params.id);
  if (!task) return res.status(404).json({ error: 'Task not found' });
  res.status(204).end();
}

module.exports = { createTask, getAllTasks, getTask, updateTask, deleteTask };
