from fastapi import FastAPI
from database import Base, engine
from book_router import router as book_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(book_router)
