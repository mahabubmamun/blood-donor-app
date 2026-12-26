from fastapi import FastAPI
from sqlalchemy import text

from database import engine
from models import Base

Base.metadata.create_all(bind = engine)


app = FastAPI()

@app.get("/")
def health_check():
    return {"status" : "ok" , "service" : "blood-donor-api"}

@app.get("/db-check")
def db_check():
    with engine.connect() as connection:
        connection.execute(text("Select 1"))
    return {"database" : "connected"}