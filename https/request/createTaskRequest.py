from marshmallow import Schema, fields
from flask import Request
from shared.exception.unprocessableEntityException import UnprocessableEntity


class CreateTaskRequest(Schema):
    title = fields.Str(required=True)
    description = fields.Str(required=True)
    completed = fields.Bool(required=False)

    def validate_request(self, req: Request) -> dict[str, str]:
        data = req.get_json(force=False, silent=False) or {}
        errors = super().validate(data)
        if errors:
            raise UnprocessableEntity(errors)
        return data
