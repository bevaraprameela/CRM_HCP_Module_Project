import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings"""
    
    # Database
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "postgresql://user:password@localhost/crm_hcp_db"
    )
    
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "your-groq-api-key")
    
    # LLM Configuration
    LLM_MODEL = "gemma2-9b-it"
    LLM_TEMPERATURE = 0.7
    LLM_MAX_TOKENS = 1024
    
    # App Configuration
    DEBUG = os.getenv("DEBUG", True)
    CORS_ORIGINS = ["http://localhost:3000", "http://localhost:5173"]
    
    # Server
    HOST = "0.0.0.0"
    PORT = 8000

settings = Settings()
