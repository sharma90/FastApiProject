from fastapi import Request
from fastapi.responses import JSONResponse
from models import AppException, AppException2
from fastapi import FastAPI

def register_exception_handlers(app):

    @app.exception_handler(AppException)
    def app_exception_handler(request: Request, exc: AppException):
        return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": exc.message,
            "status": exc.status_code
        }
    )

    @app.exception_handler(AppException2)
    def app_exception_handler(request: Request, exc: AppException2):
        return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": exc.message,
            "status": exc.status_code
        }
    )