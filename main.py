from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import scrapper

app = FastAPI()

app.include_router(scrapper.router)
app.add_middleware(CORSMiddleware,
                   allow_origins=["http://127.0.0.1:5000"],
                   allow_methods=["*"],
                   allow_headers=["*"])

@app.get("/")
def main():
    return "hello"