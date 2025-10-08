from fastapi import FastAPI, HTTPException
from models.base import Base
from routes import auth,song
from database import engine
from dotenv import load_dotenv


app =FastAPI()
load_dotenv()


app.include_router(auth.router,prefix='/auth')
app.include_router(song.router,prefix='/song')

Base.metadata.create_all(engine)