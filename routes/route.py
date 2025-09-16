from fastapi import APIRouter, Form, UploadFile ,File,Request,Depends
from auth.auths import get_current_user   
from auth.auths import create_access_token 
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from models.test import Test
from config.database import collection_name
from schema.schemas import list_serial
from passlib.context import CryptContext
from fastapi.encoders import jsonable_encoder
from bson import ObjectId
import shutil
import os
import os,shutil

router = APIRouter()
UPLOAD_FOLDER ="static/uploads"


# Templates setup (points to templates/ folder)
templates = Jinja2Templates(directory="templates")
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


#  get request method

@router.get("/")
async def get_test():
    testes = list_serial(collection_name.find())
    return {"test:" : testes, "message": "hello its testing for crud "}

# for hashed password use jwt token 

@router.get("/secure-tests")
async def get_test_secure(current_user: dict = Depends(get_current_user)):
    testes = list_serial(collection_name.find())
    return {
        "user": current_user,
        "test": testes,
        "message": "hello, this is the protected version"
    }   

@router.get("/register", response_class=HTMLResponse)
async def get_register_form(request : Request):
    return templates.TemplateResponse("register.html", {"request": request})

# post request method
# @router.post("/")
# async def post_test(test : Test):
#     collection_name.insert_one(dict(test))

@router.post("/register")
async def post_test(
    name: str = Form(...),
    email: str = Form(...),
    address : str = Form(...),
    phone_number : str = Form(...),
    password: str = Form(...),
    complete: bool = Form(False),
    image: UploadFile = File(...),
    pdf: UploadFile = File(...),
    document: UploadFile = File(...)
):
    existing_user = collection_name.find_one({"email": email})
    if existing_user:
        return{"message": "user already registered"}
    

    hashed_password = pwd_context.hash(password)
    
    data = {
        "name": name,
        "email": email,
        "address": address,
        "phone_number" : phone_number,
        "password": hashed_password, 
        "complete": complete,
        "image": image.filename,
        "pdf": pdf.filename,
        "document": document.filename,
    }
    print(data)
    

    # return 1
    if image:
        image_path = os.path.join(UPLOAD_FOLDER, image.filename)
        with open(image_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
        data["image"] = f"/{image_path}"

    if pdf:
        pdf_path = os.path.join(UPLOAD_FOLDER, pdf.filename)
        with open(pdf_path, "wb") as buffer:
            shutil.copyfileobj(pdf.file, buffer)
        data["pdf"] = f"/{pdf_path}"

    if document :
        document_path = os.path.join(UPLOAD_FOLDER, document.filename)
        with open(document_path, "wb") as buffer:
            shutil.copyfileobj(document.file, buffer)
        data["document"] = f"/{document_path}"

    token = create_access_token({"sub": email})

    encode_data= jsonable_encoder(data)

    collection_name.insert_one(data)
    return {"message": "User registered successfully", "data": encode_data , "token": token}
