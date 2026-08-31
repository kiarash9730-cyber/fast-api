from fastapi import FastAPI
from pydantic import BaseModel

d = []
app = FastAPI()

class Human(BaseModel):
    name: str
    age: int
    weight: float
    height: float


@app.get("/home")
def home():
    return "welcome to home page"



@app.post("/log-name")
def login(person: Human):
    human = Human(name=person.name, age=person.age, weight=person.weight, height=person.height)
    d.append(human)
    return "you have logged in successfully"

@app.get("/{name}")
def get_all_human(name: str):

    for user in d:
        l.append(f"{user.name} is {user.age} years old with {user.weight} kg and {user.height} centimeters")


