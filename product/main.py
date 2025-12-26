from fastapi import FastAPI
from dotenv import load_dotenv
from api import product_router
from microshop_lib.errors import add_handlers

load_dotenv()
app = FastAPI()
app.include_router(product_router)
add_handlers(app)