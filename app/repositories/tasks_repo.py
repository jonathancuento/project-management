from typing import List, Optional, Dict
from datetime import datetime
from app.extensions import db
from app.models.task import Task


class TaskRepository:

    @staticmethod
    def get_all_by_project(project_id: int) -> List[Task]:
        return Task.query.filter_by(project_id=project_id).all()

    @staticmethod
    def get_all_by_project_paginated(project_id: int, page: int = 1, per_page: int = 50) -> Dict:
        paginated = Task.query.filter_by(project_id=project_id).paginate(
            page=page, per_page=per_page, error_out=False
        )
        return {
            'items': paginated.items,
            'total': paginated.total,
            'page': page,
            'per_page': per_page,
            'pages': paginated.pages,
            'has_next': paginated.has_next,
            'has_prev': paginated.has_prev
        }

    @staticmethod
    def get_by_id(task_id: int) -> Optional[Task]:
        return Task.query.get(task_id)

    @staticmethod
    def create(project_id: int, responsible_id: int, title: str,
               description: Optional[str] = None, due_date: Optional[datetime] = None,
               created_by: int = None) -> Task:
        try:
            task = Task(
                project_id=project_id,
                responsible_id=responsible_id,
                title=title,
                description=description,
                due_date=due_date,
                created_by=created_by,
                updated_by=created_by
            )
            db.session.add(task)
            db.session.commit()
            return task
        except Exception as e:
            db.session.rollback()
            raise e

    @staticmethod
    def update(task: Task, title: Optional[str] = None, description: Optional[str] = None,
               due_date: Optional[datetime] = None, responsible_id: Optional[int] = None,
               status = None, updated_by: Optional[int] = None) -> Task:
        try:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            if due_date is not None:
                task.due_date = due_date
            if responsible_id is not None:
                task.responsible_id = responsible_id
            if status is not None:
                task.status = status
            if updated_by is not None:
                task.updated_by = updated_by

            db.session.commit()
            return task
        except Exception as e:
            db.session.rollback()
            raise e

    @staticmethod
    def delete(task: Task) -> None:
        try:
            db.session.delete(task)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            raise e
