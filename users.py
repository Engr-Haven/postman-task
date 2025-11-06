from database import db
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import text
import os
from dotenv import load_dotenv
import bcrypt
import uvicorn

load_dotenv()

app = FastAPI(title="Simple FastAPI App", version="1.0.0")


class User(BaseModel):
    id: int = Field(..., example=1)
    name: str = Field(..., example="Ayo Okunola")
    email: str = Field(..., example="i0DyM@example.com")
    password: str = Field(..., example="password123")


@app.post("/signup")
def signUp(input: User):
    try:

        duplicate_query = text("""
            SELECT * FROM users
            WHERE email = :email
        """)

        existing = db.execute(duplicate_query, {"email": input.email})
        if existing:
            print("User already exists")
            # raise HTTPException(status_code=400, detail="User already exists")

        query = text("""
             INSERT INTO users (name, email, password)
            VALUES (:name, :email, :password)
        """)

        hashedPassword = bcrypt.hashpw(
            input.password.encode('utf-8'), bcrypt.gensalt())
        print(hashedPassword)

        db.execute(query, {"name": input.name,
                   "email": input.email, "password": hashedPassword})
        db.commit()

        return {"Message": "User created successfully!",
                "Data": {"name": input.name, "email": input.email}
                }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(app, host=os.getenv("host"), port=int(os.getenv("port")))
