from fastapi import FastAPI 
from routers import scrapper

app = FastAPI()

app.include_router(scrapper.router)

@app.get("/")
def main():
    return "hello"