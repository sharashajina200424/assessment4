from jose import jwt
from datetime import timedelta,datetime
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
SECRET_KEY = "fastapi"
EXPIRE_TIME = 30
ALGORITHM = "HS256"
auth = OAuth2PasswordBearer(tokenUrl="login")
def create_access_token(data:dict):
    encode_text = data.copy()
    expire = (datetime.now()+timedelta(minutes = EXPIRE_TIME))
    encode_text.update({"exp":expire})
    token = jwt.encode(encode_text,SECRET_KEY,algorithm = ALGORITHM)
    return token

