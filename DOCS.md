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
- [x] Ride Booking with Proximity Constraints (Implemented)
- [x] Real-time Location Streaming (WebSocket + DB Persistence)
- [x] OTP Verification for Ride Initiation

## Ride Booking Flow

1.  **Rider Requests Ride:** Rider provides pickup and dropoff coordinates. The system generates a **4-digit OTP**.
2.  **System Filters Drivers:**
    *   Finds drivers with `role == DRIVER` and `is_available == True`.
    *   **Proximity Rule:** Only drivers within **1km** of the pickup location are eligible.
3.  **Notification:**
    *   **WebSocket Push:** Eligible drivers connected via WebSocket receive a `new_ride_available` event immediately.
    *   **Manual Pull:** Drivers can fetch eligible rides via `GET /api/v1/rides/available-for-driver`.
4.  **Acceptance:** Driver accepts the ride using `POST /api/v1/rides/{ride_id}/accept`. Status becomes `ACCEPTED`.
5.  **OTP Verification:** When the driver meets the rider:
    *   Rider provides the OTP (shown on their app).
    *   Driver enters OTP via the `POST /api/v1/rides/{ride_id}/start` endpoint.
    *   If OTP is correct, status becomes `IN_PROGRESS`.
6.  **Completion:** Driver completes the ride via `POST /api/v1/rides/{ride_id}/complete`. Status becomes `COMPLETED`.

## Real-time Tracking

Drivers stream their location via WebSockets (`/ws/{user_id}`). 
- The system persists these updates to the database (`users` table).
- Location updates are relayed in real-time to the active rider if they are connected.

## Distance Calculation

The system uses the Haversine formula to calculate the great-circle distance between two points on a sphere given their longitudes and latitudes.

```python
# Haversine Formula (simplified)
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in km
    dLat = radians(lat2 - lat1)
    dLon = radians(lon2 - lon1)
    a = sin(dLat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dLon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c
```
