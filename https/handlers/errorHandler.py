from flask import jsonify, request
from shared.exception.appException import AppException
from werkzeug.exceptions import HTTPException


def register_error_handlers(app):
    @app.errorhandler(AppException)
    def handle_app_exception(error: AppException):
        response = jsonify(error.to_dict())
        response.status_code = error.code
        return response

    @app.errorhandler(HTTPException)
    def handle_http_exception(error: HTTPException):
        return jsonify({
            "status": error.code,
            "error": error.name,
            "details": error.description,
            "url": request.url,
        }), error.code
