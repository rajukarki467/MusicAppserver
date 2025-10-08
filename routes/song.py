import os
from database import get_db
from middleware.auth_middleware import auth_middleware
from models.song import Song
from models.user import User
from fastapi import APIRouter, Depends,UploadFile, Form,HTTPException,File
import uuid ,bcrypt
from sqlalchemy.orm import Session
import cloudinary
import cloudinary.uploader
from cloudinary.utils import cloudinary_url

router = APIRouter()

# Read environment variables safely
cloud_name = os.getenv("CLOUD_NAME")
api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

# Cloudinary configuration
cloudinary.config( 
    cloud_name=cloud_name, 
    api_key=api_key, 
    api_secret=api_secret, 
    secure=True
)
@router.post('/upload',status_code = 201)
def upload_song(song:UploadFile = File(...) ,
                thumbnail:UploadFile = File(...), 
                artist:str =Form(...) ,
                song_name:str = Form(...),
                hex_code:str=Form(...),
                db:Session = Depends(get_db),
                auth_dict = Depends(auth_middleware)
                ):
    song_id =str(uuid.uuid4())
    song_res =cloudinary.uploader.upload(song.file,resource_type='auto',folder=f'songs/{song_id}')
    thumbnail_res =cloudinary.uploader.upload(thumbnail.file,resource_type='image',folder=f'songs/{song_id}')
    # store data in db 
    new_song= Song(
        id=song_id,
        song_name=song_name,
        artist=artist,
        hex_code=hex_code,
        song_url=song_res['url'],
        thumbnail_url = thumbnail_res['url'],
    )
    db.add(new_song)
    db.commit()
    db.refresh(new_song)
    return new_song