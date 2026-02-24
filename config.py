"""
Configuration file for the Smart Video Learning Tool
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Application configuration class"""
    
    # Flask configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'True') == 'True'
    
    # Groq API configuration (Free & Fast!)
    GROQ_API_KEY = os.getenv('GROQ_API_KEY')
    
    # YouTube Data API v3 configuration
    YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')
    
    # Application settings
    MAX_TRANSCRIPT_LENGTH = 50000  # Maximum characters to process
    QUIZ_QUESTIONS_COUNT = 10  # Exactly 10 questions as required
    
    @staticmethod
    def validate():
        """Validate required configuration"""
        if not Config.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        # YOUTUBE_API_KEY is optional - using youtube-transcript-api for now
