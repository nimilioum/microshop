from fastapi import FastAPI
from dotenv import load_dotenv
from api import product_router

load_dotenv()
app = FastAPI()
app.include_router(product_router)