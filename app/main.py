from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import meters, transformers

app = FastAPI(
    title="Urja Meter Ops API",
    description="A clean, RESTful wrapper around the Urja Meter Ops legacy portal.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(meters.router)
app.include_router(transformers.router)

@app.get("/health", tags=["Health"])
def health_check():
    """
    Check if the API wrapper is running.
    """
    return {"status": "ok"}
