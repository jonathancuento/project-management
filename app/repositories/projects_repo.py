from typing import List, Optional, Dict
from app.extensions import db
from app.models.project import Project


class ProjectRepository:

    @staticmethod
    def get_all() -> List[Project]:
        return Project.query.all()

    @staticmethod
    def get_all_paginated(page: int = 1, per_page: int = 50) -> Dict:
        paginated = Project.query.paginate(page=page, per_page=per_page, error_out=False)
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
    def get_by_id(project_id: int) -> Optional[Project]:
        return Project.query.get(project_id)

    @staticmethod
    def create(name: str, manager_id: int, created_by: int, description: Optional[str] = None) -> Project:
        try:
            project = Project(
                name=name,
                description=description,
                manager_id=manager_id,
                created_by=created_by,
                updated_by=created_by
            )
            db.session.add(project)
            db.session.commit()
            return project
        except Exception as e:
            db.session.rollback()
            raise e

    @staticmethod
    def update(project: Project, name: Optional[str] = None, description: Optional[str] = None,
               manager_id: Optional[int] = None, is_active: Optional[bool] = None,
               updated_by: Optional[int] = None) -> Project:
        try:
            if name is not None:
                project.name = name
            if description is not None:
                project.description = description
            if manager_id is not None:
                project.manager_id = manager_id
            if is_active is not None:
                project.is_active = is_active
            if updated_by is not None:
                project.updated_by = updated_by

            db.session.commit()
            return project
        except Exception as e:
            db.session.rollback()
            raise e

    @staticmethod
    def delete(project: Project) -> None:
        try:
            db.session.delete(project)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            raise e
