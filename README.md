# Collaborative To-Do REST API

A MongoDB-backed REST API built with Express and Mongoose. It provides CRUD operations for tasks and supports filtering by completion state.

## Requirements

- Node.js 20 or later and npm
- MongoDB running locally, or a MongoDB Atlas connection string
- Postman (optional; an importable collection is in `postman/`)

## Run locally

1. In this directory, install dependencies: `npm install`.
2. Copy `.env.example` to `.env` and set `MONGO_URI` to your local or Atlas MongoDB URI. Set `MONGO_DB_NAME=collaborative_todo` to isolate this project's data. For local MongoDB, the example value works when MongoDB is running on the default port.
3. Start the API with `npm start` (or `npm run dev` during development).
4. The API listens at `http://127.0.0.1:3001` by default. Check `GET /health` for server status.
5. Import `postman/Collaborative-To-Do-API.postman_collection.json` into Postman. The collection uses `baseUrl` and automatically saves a created task's ID for later requests.
6. With the server running, use `npm run demo` for a short end-to-end walkthrough. It creates a temporary task, demonstrates the successful and validation/error responses, and removes the temporary task.

Never commit `.env`; it is excluded by `.gitignore`.

For detailed database configuration and safe credential setup, see [DATABASE-SETUP.md](DATABASE-SETUP.md).

## Routes

| Method | Path | Result |
|---|---|---|
| POST | `/api/tasks` | Creates a task (201); title is required |
| GET | `/api/tasks` | Lists tasks (200) |
| GET | `/api/tasks?completed=true` | Filters completed tasks (200); accepts `true` or `false` |
| GET | `/api/tasks/:id` | Reads one task (200), or 404 if absent |
| PUT / PATCH | `/api/tasks/:id` | Validates and updates editable fields (200), or 404 if absent |
| DELETE | `/api/tasks/:id` | Removes a task (204), or 404 if absent |

Task fields: MongoDB ObjectId (`id` in JSON), `title` (required, trimmed, up to 100 characters), `description` (optional), `isCompleted` (false by default), `dueDate` (optional ISO date), and automatic `createdAt` / `updatedAt` timestamps. Invalid JSON and task validation return 400; unexpected failures return a clean 500 response.

## Example request

```http
POST /api/tasks
Content-Type: application/json

{"title":"Submit project","description":"Review the API report","isCompleted":false,"dueDate":"2026-12-20T09:00:00.000Z"}
```

Successful create response is 201, includes a `Location` header, and returns the task JSON. Successful delete returns 204 with no response body.
