from fastapi import APIRouter,Depends,status,Request,BackgroundTasks
from src.users.dtos import UserSchema,UserResponseModel,LoginSchema
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.users import controller
user_routes=APIRouter(prefix="/user")

@user_routes.post("/register",status_code=status.HTTP_201_CREATED,response_model=UserResponseModel)
async def register(body:UserSchema,bg_task:BackgroundTasks,db:Session=Depends(get_db)):
    return await controller.register(body,db,bg_task)

@user_routes.post("/login",status_code=status.HTTP_200_OK)
def login(body:LoginSchema,db:Session=Depends(get_db)):
    return controller.login(body,db)


@user_routes.get("/is_auth",response_model=UserResponseModel,status_code=status.HTTP_200_OK)
def is_auth(request:Request,db:Session=Depends(get_db)):
    return controller.is_authenticated(request,db)

