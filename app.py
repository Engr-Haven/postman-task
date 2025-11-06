from fastapi import FastAPI
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import uvicorn
import os

load_dotenv()

app = FastAPI(title="Simple FastAPI App", version="1.0.0")
data = [
    {"name": "Ayo Okunola", "age": 10, "track": "Software Engineering"},
    {"name": "Salem Ayobami", "age": 20, "track": "AI Engineering"},
    {"name": "Goodness Marbela", "age": 22, "track": "ML & Data Science"}
]


class Item(BaseModel):
    name: str = Field(..., example="Ayobamidele")
    age: int = Field(..., example=10)
    track: str = Field(..., example="AI Developer")

# decorate the app by using @app.get("/"), you can also add description here >>>


@app.get("/", description="This Endpoint returns just a message")
def root():
    return {"Message": "Welcome to my FastAPI Application"}


@app.get("/get-data")
def get_data():
    return data


@app.post("/create-data")
def create_data(req: Item):
    data.append(req.dict())
    print(data)
    return ({"Message": "Data Received", "Data": data})


@app.patch("/update-data")
def update_data(req: Item):
    for item in data:
        if item["name"] == req.name:
            item.update(req.dict())
            return ({"Message": "Data updated successfully", "Data": data})


@app.delete("/delete-data")
def delete_data(req: Item):
    for item in data:
        if item["name"] == req.name:
            data.remove(item)
            return ({"Message": "Data deleted successfully", "Data": data})


if __name__ == "__main__":
    print(os.getenv("host"))
    print(os.getenv("port"))
    uvicorn.run(app, host=os.getenv("host"), port=int(os.getenv("port")))
