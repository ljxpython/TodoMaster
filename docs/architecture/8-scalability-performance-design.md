# 8. Scalability & Performance Design

The architecture is designed to scale horizontally.

*   **Backend**: The FastAPI backend is stateless. We can run multiple instances of the Docker container behind a load balancer to handle increased traffic.
*   **Database**: MySQL can be scaled effectively. We can start with a single instance and later introduce read replicas to distribute the load for read-heavy operations. Proper indexing on foreign keys and frequently queried columns will be crucial for performance.
*   **Frontend**: The React SPA will be delivered via a **CDN** (Content Delivery Network) to ensure fast load times for users globally. We will use code-splitting by route to keep the initial bundle size small.