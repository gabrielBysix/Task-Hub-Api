from typing import List
from models.task import Task
from shared.exception.notFoundException import NotFoundException
from uuid import uuid4, UUID
from typing import Optional


class TaskService:
    tasks: List[Task] = []

    def __init__(self):
        self.tasks = []

    def create_task(self, title: str, description: str) -> Task:
        task_id = uuid4()
        task = Task(id=task_id, title=title, description=description)
        self.tasks.append(task)
        return task

    def get_tasks(self) -> List[Task]:
        return self.tasks

    def get_task_by_id(self, task_id: str) -> Task:
        task_uuid = UUID(task_id)
        task: Task = next((task for task in self.tasks if task.id == task_uuid), None)
        if not task:
            raise NotFoundException("Task not found")
        return task

    def update_task(
        self,
        task_id: str,
        title: Optional[str],
        description: Optional[str],
        completed: Optional[bool],
    ) -> Task:
        task = self.get_task_by_id(task_id)

        if not task:
            raise NotFoundException("Task not found")

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if completed is not None:
            task.completed = completed

        return task

    def delete_task(self, task_id: str) -> bool:
        task = self.get_task_by_id(task_id)

        if not task:
            raise NotFoundException("Task not found")

        self.tasks.remove(task)
        return True
