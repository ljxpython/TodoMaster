# 6. Frontend Component Structure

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
