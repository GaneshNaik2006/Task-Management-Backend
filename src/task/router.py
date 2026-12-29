from fastapi import APIRouter,Depends,status
from src.task.dtos import TaskDTO
from src.task import controller
from src.utils.db import get_db
from src.task.dtos import TaskResponseModel
task_routes=APIRouter(prefix="/task")
from src.utils.helper import is_authenticated
from src.users.models import UserModel
from typing import List


@task_routes.post("/create_task",response_model=TaskResponseModel,status_code=status.HTTP_201_CREATED)
def create_task(body:TaskDTO,db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.create_task(body,db,user)

@task_routes.get("/get_tasks",response_model=list[TaskResponseModel],status_code=status.HTTP_200_OK)
def get_tasks(db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.get_tasks(db,user)

@task_routes.get("/one_task/{task_id}",response_model=TaskResponseModel,status_code=status.HTTP_200_OK)
def one_task(task_id:int,db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.one_task(task_id,db)

@task_routes.put("/update_task/{task_id}",response_model=TaskResponseModel,status_code=status.HTTP_200_OK)
def update_task(task_id:int,body:TaskDTO,db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.update_task(task_id,body,db,user)

@task_routes.delete("/delete_task/{task_id}",response_model=None,status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int,db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controller.delete_task(task_id,db,user)



