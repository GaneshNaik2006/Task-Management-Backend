from src.task.dtos import TaskDTO
from src.task.models import TaskModel
from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.users.models import UserModel

def create_task(body:TaskDTO,db:Session,user:UserModel):
    data=body.model_dump()

    new_task=TaskModel(title=data["title"],description=data["description"],is_completed=data["is_completed"],user_id=user.id)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task



def get_tasks(db:Session,user:UserModel):

    tasks=db.query(TaskModel).filter(TaskModel.user_id==user.id).all()

  
    return tasks

def one_task(task_id:int,db:Session):
    tasks=db.query(TaskModel).all()
    #tasks=db.query(TaskModel).get(task_id) ila kuda rayochu 

    for i in tasks:
        if i.id==task_id:
            return i
    raise HTTPException(404,detail="Task ID is Incorrerct")

   

def update_task(task_id:int,body:TaskDTO,db:Session,user:UserModel):
    task:TaskModel=db.query(TaskModel).get(task_id)

    if not task:
        raise HTTPException(404,detail="Task ID is Incorrerct")
    if not task.user.id!=user.id:
        raise HTTPException(404,detail="You are not allowed to chnage other users tasks")

    task.title=body.title
    task.description=body.description
    task.is_completed=body.is_completed

    #data=body.model_dump()

    # for field,value in data.items():
        #setattr(task,field,value)


    db.add(task)
    db.commit()
    db.refresh(task)

    return task

def delete_task(task_id:int,db:Session,user:UserModel):
    task=db.query(TaskModel).get(task_id)

    if not task:
            raise HTTPException(404,detail="Task ID is Incorrerct")
    if not task.user.id!=user.id:
            raise HTTPException(404,detail="You are not allowed to delete")
    
    db.delete(task)
    db.commit()
    

    return None



