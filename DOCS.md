# Ride Booking App Documentation

## Tech Stack

### Backend
- **Framework:** FastAPI (Asynchronous)
- **Architecture:** Enterprise Modular (DDD influenced)
  - **Pattern:** Router -> Service -> Repository
- **Database:** PostgreSQL with SQLAlchemy (Async)
- **Messaging:** Kafka (aiokafka)
- **Containerization:** Docker & Kubernetes (planned)

### Frontend
- **Framework:** Nuxt.js 3
- **UI Library:** PrimeVue & Tailwind CSS

## Backend Structure Breakdown

```
backend/
├── main.py                 # FastAPI Entry point
├── src/
│   ├── config/             # Settings & DB Connections
│   ├── core/               # Base Repository & Shared Security
│   ├── database/models/    # Domain Models (User, Ride)
│   ├── features/           # Modular Domains
│   │   ├── auth/           # Auth Feature (Router, Service, Repo)
│   │   ├── user/           # User Management
│   │   └── ride/           # Ride Booking Logic
│   └── middlewares/        # Custom Middlewares
├── Dockerfile
└── requirements.txt
```

## Implementation Progress
- [x] Initial Project Structure
- [x] Enterprise Modular Refactoring
- [x] Async Database Configuration
- [x] Base Repository Pattern
- [x] Auth Feature (Signup/Login)
- [x] Frontend Nuxt.js Scaffold
- [x] Modern UI Landing Page
