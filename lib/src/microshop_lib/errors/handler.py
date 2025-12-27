from .errors import *
from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse

def add_handlers(app: FastAPI):
    app.add_exception_handler(ObjectNotFoundError, not_found_handler)
    app.add_exception_handler(ObjectChangedError, object_changed_handler)
    app.add_exception_handler(DomainError, domain_error_handler)

def not_found_handler(request: Request, exc):
    return JSONResponse(
        status_code=404,
        content={"message": str(exc)},
    )

def object_changed_handler(request: Request, exc):
    return JSONResponse(
        status_code=400,
        content={"message": str(exc)},
    )

def domain_error_handler(request: Request, exc):
    return JSONResponse(
        status_code=400,
        content={"message": str(exc)},
    )