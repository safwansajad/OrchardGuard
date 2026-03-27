from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import disease, risk, advice

app = FastAPI(
    title="OrchardGuard API",
    description="Backend API for apple disease detection and crop risk management",
    version="1.0.0"
)

# CORS middleware for Android app communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include route modules
app.include_router(disease.router, prefix="/api/disease", tags=["Disease Detection"])
app.include_router(risk.router, prefix="/api/risk", tags=["Risk Assessment"])
app.include_router(advice.router, prefix="/api/advice", tags=["Recommendations"])

@app.get("/")
async def root():
    return {
        "message": "OrchardGuard API",
        "version": "1.0.0",
        "status": "operational"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
