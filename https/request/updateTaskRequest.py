from marshmallow import Schema, fields
from flask import Request
from shared.exception.unprocessableEntityException import UnprocessableEntity


class UpdateTaskRequest(Schema):
    title = fields.Str(required=False, allow_none=True)  
    description = fields.Str(required=False, allow_none=True)  
    completed = fields.Bool(required=False, allow_none=True)  

    def validate_request(self, req: Request) -> dict:
        data = req.get_json(force=False, silent=False) or {}
        errors = super().validate(data)
        if errors:
            raise UnprocessableEntity(errors)
        return data
