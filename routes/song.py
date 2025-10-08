import os
from database import get_db
from middleware.auth_middleware import auth_middleware
from models.user import User
from fastapi import APIRouter, Depends,UploadFile, Form,HTTPException,File
import uuid ,bcrypt
from sqlalchemy.orm import Session
import cloudinary
import cloudinary.uploader
from cloudinary.utils import cloudinary_url


router = APIRouter()





# Configuration       
cloudinary.config( 
    cloud_name = "dezror8i5", 
    api_key = "766584851734252", 
    api_secret = "dD-xBCOlRYoRiPYanz4RrsW_k7Y", 
    secure=True
)

@router.post('/upload')
def upload_song(song:UploadFile = File(...) ,
                thumbnail:UploadFile = File(...), 
                artist:str =Form(...) ,
                song_name:str = Form(...),
                hex_code:str=Form(...),
                db:Session = Depends(get_db),
                auth_dict = Depends(auth_middleware)
                ):
    pass