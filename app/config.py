import os

class Settings:
    PORTAL_BASE_URL: str = os.getenv("PORTAL_BASE_URL", "https://urja-ops.flockenergy.tech")
    PORTAL_EMAIL: str = os.getenv("PORTAL_EMAIL", "operator@urja.local")
    PORTAL_PASSWORD: str = os.getenv("PORTAL_PASSWORD", "urja-ops-2026")

settings = Settings()
