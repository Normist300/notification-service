from uuid import UUID

from app.application.exceptions import EventIdConflictError
from app.application.ports.uow import UnitOfWork
from app.domain.entities import Notification
from app.domain.enums import NotificationChannel


class NotificationService:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def accept_notification(
            self,
            *,
            event_id: UUID,
            project_id: str,
            recipient_id: str,
            channel: NotificationChannel,
            text: str,
    ) -> None:
        notification = Notification(
            event_id=event_id,
            project_id=project_id,
            recipient_id=recipient_id,
            channel=channel,
            text=text,
        )

        async with self.uow as uow:
            stored = await uow.notifications.get_or_add(notification)

            if (
                stored.recipient_id != recipient_id
                or stored.channel != channel
                or stored.text != text
            ):
                raise EventIdConflictError(project_id=project_id, event_id=event_id)

            await uow.commit()