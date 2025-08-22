# 5. Non-Functional Requirements (NFRs)

*   **Performance**:
    *   Initial application load time must be under 3 seconds.
    *   UI response time for common actions (e.g., creating a task) must be under 200ms.
    *   Cross-device data sync should complete within 2 seconds under normal network conditions.
*   **Reliability**:
    *   The service must have an uptime of at least 99.9%.
    *   Critical data (tasks, user info) must be backed up regularly to prevent data loss.
*   **Usability**:
    *   The user interface must be clean, intuitive, and self-explanatory.
    *   A new user should be able to understand and use the core features within 5 minutes without a tutorial.
*   **Security**:
    *   All communication between the client and server must be encrypted using TLS 1.2 or higher.
    *   All user data at rest must be encrypted (AES-256).
    *   Passwords must be securely hashed using a modern algorithm (e.g., bcrypt).
*   **Scalability**:
    *   The architecture must be designed to support a growing user base (from 1,000 to 100,000 active users) without significant performance degradation.

---
