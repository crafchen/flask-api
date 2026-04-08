import os

class Config:
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongodb_db:27017/")
    DB_NAME = "device_management"
    PORT = int(os.getenv("PORT", 5000))
    DEBUG = os.getenv("DEBUG", "True") == "True"