from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from tinydb import TinyDB, Query

class User(BaseModel):
    name:Optional[str] = None
    email:str
    
    
app=FastAPI()

db = TinyDB('db.json')
Usuario = Query()
@app.get("/")
def index():
    return {"message": "Seja bem vindo ao FastAPI!"}

@app.get("/users/")
def get_all_users():
    return db.all()

@app.post("/users/")
def create_user(user:User):
    db.insert(dict(user))
    return {"msg": "Usuário criado com sucesso!", "user": user}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id":user_id}



@app.put("/users/{name}")
def update_user(user:User,name:str):
    db.update({'name': user.name,'email':user.email}, Usuario.name == name)
    return {"msg": "Usuário actualizado com sucesso!", "user": user}


@app.delete("/users/{name}")
def delete_user(name:str):
    db.remove(Usuario.name == name)
    return {"msg": f"Usuário {name} deletado com sucesso!"}


