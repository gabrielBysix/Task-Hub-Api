from shared.exception.appException import AppException
from flask import request



class UnprocessableEntity(AppException):
    def __init__(self, errors: dict):
        super().__init__(errors)
        self.code = 422
        self.description = "Unprocessable Entity"

    def to_dict(self):
        return {
            "error": self.description,
            "status": self.code,
            "details": self.errors,
            "url": request.base_url,
        }