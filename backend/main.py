from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.config.settings import settings
from src.features.auth.router import router as auth_router
from src.features.user.router import router as user_router
from src.features.ride.router import router as ride_router
from src.features.ride.websocket import router as ride_ws_router
from src.features.admin.router import router as admin_router
from src.features.driver.router import router as driver_router
from src.core.kafka_producer import kafka_producer

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(user_router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
app.include_router(ride_router, prefix=f"{settings.API_V1_STR}/rides", tags=["rides"])
app.include_router(ride_ws_router, tags=["websockets"])
app.include_router(admin_router, prefix=f"{settings.API_V1_STR}/admin", tags=["admin"])
app.include_router(driver_router, prefix=f"{settings.API_V1_STR}/driver", tags=["driver"])

@app.on_event("startup")
async def startup_event():
    await kafka_producer.start()

@app.on_event("shutdown")
async def shutdown_event():
    await kafka_producer.stop()

@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME}"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
