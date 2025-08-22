# 4. Database Design

The database schema is designed to be normalized to ensure data integrity and flexibility.

## 4.1. Entity-Relationship Diagram (ERD)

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

## 4.2. Table Definitions
*   **users**: Stores user account information.
*   **projects**: Stores project/list information. `owner_id` links to the user who created it.
*   **project_members**: A pivot table to manage the many-to-many relationship between users and projects.
*   **tasks**: The core table for tasks. `project_id` links to its parent project, `assignee_id` to the responsible user.
*   **subtasks**: A simple table for checklist items within a task.
*   **comments**: Stores comments made on tasks.

---
