# 3. Technology Stack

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
