# 2. High-Level Architecture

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
