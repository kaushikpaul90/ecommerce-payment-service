import os

class Settings:
    SERVICE_NAME = "payment-service"
    FAILURE_MODE = os.getenv("FAILURE_MODE", "NONE")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()
