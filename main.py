from fastapi import FastAPI
from models.base import Base
from routes import auth, song
from database import engine
import cloudinary
import os
from dotenv import load_dotenv

# Initialize FastAPI app
app = FastAPI()

# Load environment variables
load_dotenv()



# Include routes
app.include_router(auth.router, prefix='/auth')
app.include_router(song.router, prefix='/song')

# Create database tables
Base.metadata.create_all(engine)
