from werkzeug.exceptions import HTTPException
from typing import Dict, Any, List
from flask import request
from abc import ABC, abstractmethod


class AppException(HTTPException, ABC):
    code: int = 500
    description: str = "Application Error"

    def __init__(
        self, message: str = None, code: int = None, errors: Dict[str, List[str]] = None
    ) -> None:
        super().__init__(description=message or self.description)
        if code:
            self.code = code
        self.errors = errors or {}
        self.url = request.base_url

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        pass
