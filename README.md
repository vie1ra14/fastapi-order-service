# FastAPI Order Service API


A RESTful API built with FastAPI that provides authentication using JWT (access and refresh tokens) and order management endpoints.



## Features

- 🔐 JWT Authentication (Access & Refresh Tokens)

- 👤 User authentication endpoints (login/register)

- 🔄 Token refresh flow

- 📦 Order management (CRUD operations)

- ⚡ FastAPI for high performance

- 🧩 Modular and scalable structure

<br>


## 🛠️ Tech Stack

- **FastAPI** — High-performance web framework

- **Python** — Core language

- **SQLAlchemy** — ORM for database access

- **Alembic** — Database migrations

- **Pydantic** — Data validation & serialization

- **JWT (python-jose)** — Authentication & authorization

- **Passlib + Bcrypt** — Secure password hashing

- **Uvicorn** — ASGI server

- **Python-dotenv** — Environment variable management


<br>

## ⚙️ Installation

```bash
# Clone the repository
git clone https://github.com/your-username/fastapi-auth-orders-api.git

# Enter the project folder
cd fastapi-auth-orders-api

# Create virtual environment
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```
<br>

## 🔐 Authentication Flow
1. User logs in and receives:
    - Access Token (short-lived)
    - Refresh Token (long-lived)

2. Use Access Token to access protected routes

3. When expired, use Refresh Token to get a new Access Token


## ▶️ Running the Project
```bash
uvicorn app.main:app --reload

API will be available at:

http://127.0.0.1:8000
```

## 📌 Endpoints
<br>

![API endpoints](https://raw.githubusercontent.com/vie1ra14/fastapi-order-service/refs/heads/assets/image/image.png)

<br>

---

### Developed by vie1ra14
