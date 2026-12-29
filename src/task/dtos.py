from pydantic import BaseModel

class TaskDTO(BaseModel):
    
    title:str
    description:str
    is_completed:bool=False

class TaskResponseModel(BaseModel):
    id:int
    title:str
    description:str
    is_completed:bool=False
    user_id:int|None=0

    


