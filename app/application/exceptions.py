from uuid import UUID


class ApplicationError(Exception): ...


class EventIdConflictError(ApplicationError):
    """
    Конфликт исходных данных ивента в рамках одного проекта
    """
    def __init__(self, project_id: str, event_id: UUID) -> None:
        self.project_id = project_id
        self.event_id = event_id
        super().__init__(
            f"Event conflict: project_id={project_id}, event_id={event_id}"
        )