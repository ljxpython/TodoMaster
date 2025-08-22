# Architecture Design Document: TodoMaster

## 1. Introduction

### 1.1. Purpose
This document outlines the complete technical architecture for the TodoMaster MVP. It is based on the requirements defined in the **Product Requirements Document (PRD)** and is intended to guide the development team.

### 1.2. Architectural Goals
*   **Scalability**: The system must be able to grow from 1,000 to 100,000 users without major redesigns.
*   **Performance**: Ensure a fast and responsive user experience, with API responses under 200ms and data sync under 2s.
*   **Security**: Implement robust security measures to protect user data at all layers.
*   **Maintainability**: Create a clean, well-structured codebase that is easy to understand, modify, and extend.

---

## 2. High-Level Architecture

We will adopt a classic **Single Page Application (SPA) + RESTful API** architecture. This model provides a clear separation of concerns between the frontend and backend, allowing for independent development and scaling.

```mermaid
graph TD
    User[👤 User] -->|Interacts with| Frontend[React SPA]
    Frontend -->|HTTPS (REST API Calls)| Backend[Python FastAPI Server]
    Backend -->|CRUD Operations| Database[(MySQL / SQLite)]
    Backend -->|Async Tasks| AI_Worker[AI Worker (Optional)]
```

*   **Frontend**: A React-based SPA that runs in the user's browser, responsible for all UI rendering and user interaction.
*   **Backend**: A Python FastAPI service that exposes a RESTful API. It handles all business logic, data processing, and communication with the database.
*   **Database**: A relational database for persistent data storage.
*   **AI Worker (Future)**: For computationally intensive AI tasks, we can offload them to a separate background worker queue to avoid blocking the main API.

---

## 3. Technology Stack

This stack is chosen based on your preferences and its ability to meet our architectural goals.

| Layer    | Technology                                    | Justification                                                                                             |
| :------- | :-------------------------------------------- | :-------------------------------------------------------------------------------------------------------- |
| **Frontend** | **React** (with Vite)                         | Excellent ecosystem, component-based architecture, and high performance. Vite provides a fast development experience. |
|          | **Magic UI Design**                           | A modern, beautiful component library as per your preference, ensuring a high-quality UI with less effort.      |
|          | **Zustand** (or Redux Toolkit)                | For predictable and scalable state management. Zustand is simpler, Redux is more powerful for complex states. |
|          | **Axios**                                     | A reliable, promise-based HTTP client for making API requests.                                            |
| **Backend**  | **Python 3.10+**                              | A mature language with a rich ecosystem for web development and AI/ML.                                    |
|          | **FastAPI**                                   | A high-performance, modern Python web framework with automatic data validation and API documentation.       |
|          | **Tortoise-ORM**                              | An easy-to-use async ORM that integrates seamlessly with FastAPI's async nature.                         |
|          | **Pydantic**                                  | Used by FastAPI for data validation, ensuring data integrity at the API boundary.                         |
| **Database** | **SQLite** (Development) / **MySQL** (Production) | SQLite is simple for local development. MySQL is robust, reliable, and scalable for production use.       |
| **AI Engine**| **spaCy** / **NLTK**                          | For Natural Language Processing (NLP) tasks like the "Smart Add" feature.                                 |
| **Deployment**| **Docker**                                    | For containerizing the frontend and backend applications, ensuring consistent environments.               |
|          | **Nginx**                                     | As a high-performance reverse proxy and for serving the static frontend files.                            |

---

## 4. Database Design

The database schema is designed to be normalized to ensure data integrity and flexibility.

### 4.1. Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
    USERS {
        int id PK
        varchar email UK
        varchar hashed_password
        varchar full_name
        varchar avatar_url
        datetime created_at
        datetime updated_at
    }

    PROJECTS {
        int id PK
        varchar name
        int owner_id FK
        datetime created_at
        datetime updated_at
    }

    TASKS {
        int id PK
        varchar title
        text description
        varchar status
        varchar priority
        datetime due_date
        int project_id FK
        int assignee_id FK
        datetime created_at
        datetime updated_at
    }

    SUBTASKS {
        int id PK
        varchar title
        bool completed
        int task_id FK
    }

    COMMENTS {
        int id PK
        text content
        int user_id FK
        int task_id FK
        datetime created_at
    }

    PROJECT_MEMBERS {
        int user_id PK, FK
        int project_id PK, FK
    }

    USERS ||--o{ PROJECTS : "owns"
    USERS ||--|{ PROJECT_MEMBERS : "is member of"
    PROJECTS ||--|{ PROJECT_MEMBERS : "has member"
    PROJECTS ||--o{ TASKS : "contains"
    USERS ||--o{ TASKS : "is assigned"
    TASKS ||--o{ SUBTASKS : "has"
    TASKS ||--o{ COMMENTS : "has"
    USERS ||--o{ COMMENTS : "writes"
```

### 4.2. Table Definitions
*   **users**: Stores user account information.
*   **projects**: Stores project/list information. `owner_id` links to the user who created it.
*   **project_members**: A pivot table to manage the many-to-many relationship between users and projects.
*   **tasks**: The core table for tasks. `project_id` links to its parent project, `assignee_id` to the responsible user.
*   **subtasks**: A simple table for checklist items within a task.
*   **comments**: Stores comments made on tasks.

---

## 5. API Architecture

The API will be RESTful, resource-oriented, and use JSON for requests and responses. All endpoints will be protected and require authentication, except for registration and login.

### 5.1. Authentication (`/auth`)
*   `POST /auth/register`: Create a new user account.
*   `POST /auth/login`: Authenticate a user and return a JWT.
*   `POST /auth/login/google`: Handle OAuth2 with Google.

### 5.2. Projects (`/api/projects`)
*   `GET /`: Get all projects for the authenticated user.
*   `POST /`: Create a new project.
*   `GET /{project_id}`: Get details of a single project.
*   `PUT /{project_id}`: Update a project.
*   `DELETE /{project_id}`: Delete a project.
*   `POST /{project_id}/members`: Invite a user to a project.

### 5.3. Tasks (`/api/tasks`)
*   `GET /`: Get tasks based on filters (e.g., `project_id`, `due_date=today`).
*   `POST /`: Create a new task.
*   `GET /{task_id}`: Get details of a single task.
*   `PUT /{task_id}`: Update a task (e.g., change status, due date).
*   `DELETE /{task_id}`: Delete a task.
*   `POST /{task_id}/comments`: Add a comment to a task.

---

## 6. Frontend Component Structure

The React application will be structured logically to separate concerns and promote reusability.

*   **`/src/pages`**: Top-level components representing a full view (e.g., `ProjectPage.jsx`, `TodayPage.jsx`, `LoginPage.jsx`).
*   **`/src/components`**: Reusable UI components.
    *   **`/shared`**: Atomic components like `Button.jsx`, `Input.jsx`, `Modal.jsx`.
    *   **`/layout`**: Structural components like `Sidebar.jsx`, `Header.jsx`.
    *   **`/features`**: Components related to a specific feature, e.g., `TaskItem.jsx`, `TaskList.jsx`, `AddTaskForm.jsx`.
*   **`/src/hooks`**: Custom React hooks (e.g., `useAuth.js`, `useTasks.js`).
*   **`/src/store`**: Global state management logic (Zustand/Redux).
*   **`/src/api`**: Functions for making API calls (Axios instances).

---

## 7. Security Considerations

Security is a primary concern and will be addressed at multiple levels.

*   **Authentication**: Use **JWT (JSON Web Tokens)** with short-lived access tokens and long-lived refresh tokens to secure the API.
*   **Authorization**: Backend logic will enforce strict ownership checks. A user can only access or modify their own data or data within projects they are a member of.
*   **Data in Transit**: All communication between client and server will be encrypted with **HTTPS/TLS**.
*   **Data at Rest**: User passwords will be hashed using **bcrypt**. Sensitive data in the production database will be encrypted.
*   **Input Validation**: FastAPI with Pydantic will automatically validate all incoming API request data to prevent injection attacks and ensure data integrity.

---

## 8. Scalability & Performance Design

The architecture is designed to scale horizontally.

*   **Backend**: The FastAPI backend is stateless. We can run multiple instances of the Docker container behind a load balancer to handle increased traffic.
*   **Database**: MySQL can be scaled effectively. We can start with a single instance and later introduce read replicas to distribute the load for read-heavy operations. Proper indexing on foreign keys and frequently queried columns will be crucial for performance.
*   **Frontend**: The React SPA will be delivered via a **CDN** (Content Delivery Network) to ensure fast load times for users globally. We will use code-splitting by route to keep the initial bundle size small.