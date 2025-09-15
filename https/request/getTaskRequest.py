from marshmallow import Schema, fields
from flask import Request
from shared.exception.unprocessableEntityException import UnprocessableEntity


class GetTaskRequest(Schema):
    slug = fields.UUID(required=True)

    def validate_request(self, req: Request) -> dict[str, str]:
        data = req.get_json(force=False, silent=False) or {}
        errors = super().validate(data)
        if errors:
            raise UnprocessableEntity(errors)
        return data

    def validate_query(self, req: Request) -> dict[str, str]:
        data = req.args.to_dict()
        errors = super().validate(data)
        if errors:
            raise UnprocessableEntity(errors)
        return data

    def validate_path(self, params: dict) -> dict[str, str]:
        errors = super().validate(params)
        if errors:
            raise UnprocessableEntity(errors)
        return params
