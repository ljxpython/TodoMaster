# 5. API Architecture

The API will be RESTful, resource-oriented, and use JSON for requests and responses. All endpoints will be protected and require authentication, except for registration and login.

## 5.1. Authentication (`/auth`)
*   `POST /auth/register`: Create a new user account.
*   `POST /auth/login`: Authenticate a user and return a JWT.
*   `POST /auth/login/google`: Handle OAuth2 with Google.

## 5.2. Projects (`/api/projects`)
*   `GET /`: Get all projects for the authenticated user.
*   `POST /`: Create a new project.
*   `GET /{project_id}`: Get details of a single project.
*   `PUT /{project_id}`: Update a project.
*   `DELETE /{project_id}`: Delete a project.
*   `POST /{project_id}/members`: Invite a user to a project.

## 5.3. Tasks (`/api/tasks`)
*   `GET /`: Get tasks based on filters (e.g., `project_id`, `due_date=today`).
*   `POST /`: Create a new task.
*   `GET /{task_id}`: Get details of a single task.
*   `PUT /{task_id}`: Update a task (e.g., change status, due date).
*   `DELETE /{task_id}`: Delete a task.
*   `POST /{task_id}/comments`: Add a comment to a task.

---
