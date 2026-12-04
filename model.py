from pydantic import BaseModel

class product(BaseModel):
    id:int 
    name:str
    age:int
    salary:float