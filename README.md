# 📚 Book AI – Intelligent Book Management System

An intelligent, production-ready book management system built with **FastAPI**, **PostgreSQL**, and a **locally running Llama3 (Ollama) model**.  
The system supports full CRUD operations on books, user reviews, AI-generated summaries, and personalized book recommendations, all exposed via a secure RESTful API.

---

## 🚀 Features

- ✅ User authentication with JWT (role-based access control)
- 📚 Book CRUD (Create, Read, Update, Delete)
- ✍️ User reviews and ratings
- 🧠 AI-generated book summaries using Llama3 (Ollama)
- 🧠 AI-generated review summaries
- ⭐ Aggregated book ratings
- 🎯 Personalized book recommendations
- ⚡ Fully asynchronous (FastAPI + async SQLAlchemy)
- 🐳 Docker & Docker Compose based deployment
- 🧪 Unit and API tests with pytest
- 📖 Auto-generated API documentation (Swagger)

---

## 🏗️ Architecture Overview

The project follows a **clean, modular architecture**:
```
app/
├── api/ # API route definitions
├── core/ # Security, config, logging, dependencies
├── db/ # Database session and base
├── models/ # SQLAlchemy ORM models
├── repositories/ # Data access layer (DB queries)
├── schemas/ # Pydantic request/response models
├── services/ # Business logic & AI integration
└── main.py # FastAPI application entry point
```


- **Repositories** handle database interaction
- **Services** contain business logic and AI calls
- **API layer** is thin and declarative
- **AI model** runs externally (Ollama)

---

## 🧠 AI Model Integration

- The application integrates with a **locally running Ollama Llama3 model**
- The API communicates with Ollama using HTTP (`httpx`)
- Ollama runs outside Docker and is accessed via:

http://host.docker.internal:11434


This design keeps the API container lightweight and cloud-ready.

---

## 🔐 Authentication & Authorization

- JWT-based authentication
- Role-based access control:
  - `admin`: full access
  - `user`: restricted to own books/reviews
- Passwords hashed using **Argon2**
- OAuth2 password flow (`/auth/login`)

---

## 🗄️ Database Schema

### Books Table
| Field | Type |
|-----|-----|
| id | Integer (PK) |
| title | String |
| author | String |
| genre | String |
| year_published | Integer |
| summary | Text |
| created_by | Foreign Key (users.id) |
| created_at | Timestamp |

### Reviews Table
| Field | Type |
|-----|-----|
| id | Integer (PK) |
| book_id | Foreign Key |
| user_id | Integer |
| review_text | Text |
| rating | Integer (1–5) |
| created_at | Timestamp |

---

## 🐳 Running the Application (Docker)

### 1️⃣ Prerequisites
- Docker
- Docker Compose
- Ollama running locally with Llama3 model

```bash
ollama run llama3
```
### 2️⃣ Environment Setup
Create a .env file using the example:
```bash
cp .env.example .env
```
Edit values as needed.

### 3️⃣ Start the Application
```bash
docker compose up --build
```

- API → http://localhost:8000
- Swagger Docs → http://localhost:8000/docs

Database migrations are automatically applied using Alembic at startup.

## 📡 API Endpoints

### Authentication
- POST /auth/register
- POST /auth/login

### Books
- POST /books/add_book
- GET /books
- GET /books/{id}
- PUT /books/{id}
- DELETE /books/{id}
- GET /books/{id}/summary

### Reviews
- POST /books/{id}/reviews
- GET /books/{id}/reviews

### AI
- POST /generate-summary

### Recommendations
- GET /recommendations

Full interactive documentation is available via Swagger UI.

## 🧪 Running Tests

Tests are located in the root-level tests/ directory.

Run tests locally
```bash
pytest -v
```

Run tests using Docker
```bash
docker compose run api pytest
```

- Async tests using pytest-asyncio
- External AI calls are mocked
- Tests cover auth, books, reviews, and recommendations

## 🔒 Security Considerations

- JWT authentication
- Password hashing with Argon2
- Non-root Docker container
- Environment-based configuration
- No secrets committed to source control

## ☁️ Cloud Readiness

While this project uses Docker Compose locally, it is designed to be easily deployed on:
- AWS EC2 / ECS
- GCP Cloud Run
- Azure Container Apps

PostgreSQL can be replaced with managed services like AWS RDS.

## 🔮 Future Improvements

- Redis caching for recommendations
- Rate limiting
- CI/CD pipeline (GitHub Actions)
- Horizontal scaling
- AI fine-tuning for recommendations

## 👨‍💻 Author

### Dhawal Upadhyay
- Senior Software Engineer