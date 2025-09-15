from shared.exception.appException import AppException
from flask import request


class NotFoundException(AppException):

    def __init__(self, errors: dict):
        super().__init__(errors=errors)
        self.code = 404
        self.description = "Resource not found"

    def to_dict(self):
        return {
            "status": self.code,
            "error": self.description,
            "details": self.errors,
            "url": request.url,
        }
