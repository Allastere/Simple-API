from fastapi import FastAPI, status, Body
from pydantic import BaseModel
from datetime import datetime
from fastapi.responses import JSONResponse


class Person(BaseModel):
    id : int
    name : str
    age : int

class CreatePerson(BaseModel):
    name: str
    age: int

app = FastAPI()

global_id = 1
people: list[Person] = []

def find_person(id):
    for person in people:
        if person.id == id:
            return person
    return None


@app.get("/users")
def get_people():
    return people

@app.get("/users/{id}")
def get_person(id: int):
    person = find_person(id)
    if person is None:
        return JSONResponse(
            status_code= status.HTTP_404_NOT_FOUND, 
            content={"message": "Not found"})
    return person

@app.post("/users")
def create_person(person: CreatePerson):
    global global_id
    new_person = Person(
        id = global_id,
        name = person.name,
        age = person.age
    )
    global_id += 1
    people.append(new_person)
    return new_person

@app.put("/users/{id}")
def edit_person(id: int, data: CreatePerson):
    person = find_person(id)
    if person is None:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND, 
            content={"message": "Not found"})
    person.name = data.name
    person.age = data.age
    return person

@app.delete("/users/{id}")
def delete_person(id : int):
    person = find_person(id)
    if person == None:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND, 
            content={"message": "Not found"})
    people.remove(person)
    return person