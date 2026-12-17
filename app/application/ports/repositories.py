from typing import Protocol

from app.domain.entities import Notification


class NotificationRepository(Protocol):
    async def get_or_add(self, notification: Notification) -> Notification:
        """
        Возращает уведомление
        Если уведомление НЕТ в бд, то добавляет его в бд
        Если уведомление ЕСТЬ в бд, то возращает его по паре (project_id, event_id)
        """
        ...