# DevOps FastAPI App

Simple FastAPI application containerized with Docker.
This project demonstrates a basic DevOps workflow using Docker, Docker Compose,
environment variables, and CI with GitHub Actions.

SCREENS

<img width="642" height="201" alt="image" src="https://github.com/user-attachments/assets/0d99dba6-f03e-4ed3-bbd9-2f44f5a947ab" />

<img width="621" height="165" alt="image" src="https://github.com/user-attachments/assets/5bcd7e5b-9ff9-486c-b798-e5f93b0695fd" />

<img width="579" height="222" alt="image" src="https://github.com/user-attachments/assets/1c3f3d26-7cbf-402a-b52a-7b5587e286c6" />

TECH STACK
- Python (FastAPI)
- PostgreSQL
- Docker
- Docker Compose
- GitHub Actions (CI)

RUN WITH DOCKER

Prerequisites:
- Docker
- Docker Compose

STEPS TO RUN THE APPLICATION

1. Clone the repository
```
git clone https://github.com/Bekarys2005/devops-fastapi-app.git
cd devops-fastapi-app
```

3. Create environment file
```
cp .env.example .env

```

5. Build and start containers
```
docker compose up --build

```

7. Open the application in browser
```
http://localhost:8000
```

AVAILABLE ENDPOINTS
/        - application status
/health - health check endpoint
/env    - environment variables
/db     - database connectivity check

