from flask import Flask, jsonify, request, Response
from https.handlers.errorHandler import register_error_handlers
from https.request.createTaskRequest import CreateTaskRequest
from https.request.updateTaskRequest import UpdateTaskRequest
from https.request.getTaskRequest import GetTaskRequest
from shared.exception.appException import AppException
from datetime import datetime
from service.taskService import TaskService
from shared.hypermedia.hypermediabuilder import HypermediaBuilder

app = Flask(__name__)

register_error_handlers(app)

service = TaskService()


@app.route("/", methods=["GET"])
def get_task() -> Response:

    return (
        jsonify(
            {
                "health": "ok",
                "version": "1.0.0",
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }
        ),
        200,
    )


@app.route("/task", methods=["POST"])
def create_task():
    try:
        schema = CreateTaskRequest()
        data = schema.validate_request(request)
        task = service.create_task(data["title"], data["description"])
        response = {
            "data": task.to_dict(),
            "_meta": {
                "_links": HypermediaBuilder.build(
                    resource_name="task",
                    resource_id=task.id,
                    actions=["self", "update", "delete"],
                )
            },
        }

        return jsonify(response), 201

    except AppException as e:
        return jsonify(e.to_dict()), e.code


@app.route("/tasks", methods=["GET"])
def list_tasks():
    tasks = service.get_tasks()
    response = {
        "data": [
            {
                **task.to_dict(),
                "_meta": {
                    "_links": HypermediaBuilder.build(
                        resource_name="task",
                        resource_id=task.id,
                        actions=["self", "update", "delete"],
                    )
                },
            }
            for task in tasks
        ]
    }

    return jsonify(response), 200


@app.route("/task/<slug>", methods=["GET"])
def get_task_by_slug(slug):
    try:
        schema = GetTaskRequest()
        data = schema.validate_path({"slug": slug})
        task = service.get_task_by_id(data["slug"])
        response = {
            "data": task.to_dict(),
            "_meta": {
                "_links": HypermediaBuilder.build(
                    resource_name="task",
                    resource_id=task.id,
                    actions=["self", "update", "delete"],
                )
            },
        }

        return jsonify(response), 200

    except AppException as e:
        return jsonify(e.to_dict()), e.code


@app.route("/task/<slug>", methods=["PATCH"])
def update_task(slug):
    try:
        schema = GetTaskRequest()
        slug = schema.validate_path({"slug": slug})
        schema = UpdateTaskRequest()
        data = schema.validate_request(request)

        task = service.update_task(
            slug.get("slug"),
            data.get("title"),
            data.get("description"),
            data.get("completed"),
        )

        response = {
            "data": task.to_dict(),
            "_meta": {
                "_links": HypermediaBuilder.build(
                    resource_name="task",
                    resource_id=task.id,
                    actions=["self", "update", "delete"],
                )
            },
        }

        return jsonify(response), 200

    except AppException as e:
        return jsonify(e.to_dict()), e.code


@app.route("/task/<slug>", methods=["DELETE"])
def delete_task(slug):
    try:
        schema = GetTaskRequest()
        data = schema.validate_path({"slug": slug})
        service.delete_task(data["slug"])
        return jsonify(), 204

    except AppException as e:
        return jsonify(e.to_dict()), e.code


if __name__ == "__main__":
    app.run(debug=True)
