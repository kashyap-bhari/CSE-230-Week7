# Database setup

This API uses Mongoose to persist tasks in MongoDB. The project selects the `collaborative_todo` database so demo data stays separate from other databases on the cluster.

## Environment

1. Install Node.js 20 or later and run `npm install` in this folder.
2. Copy `.env.example` to `.env`.
3. For a local MongoDB server, keep the sample `MONGO_URI=mongodb://127.0.0.1:27017/collaborative_todo`. For MongoDB Atlas, replace the value with your own connection string from Atlas or Compass. Do not commit or share `.env`.
4. Leave `MONGO_DB_NAME=collaborative_todo` in place and use `PORT=3001` (port 3000 may be occupied by another Week 7 project).
5. Start the API with `npm start`. The server reports a successful database connection before accepting requests.
6. Import `postman/Collaborative-To-Do-API.postman_collection.json` in Postman. The collection base URL is `http://127.0.0.1:3001`.

In Atlas, add the client machine's current IP address under **Network Access** and create or use a database user with access to the project database. If an Atlas credential was exposed, rotate it in Atlas and update the local `.env` value. Keep secrets out of screenshots and source control.

## Verify persistence

Create a task with `POST /api/tasks`, then read it with `GET /api/tasks/:id`. Restart the API and read it again; MongoDB retains the document across server restarts. `GET /health` confirms the API process is available.
