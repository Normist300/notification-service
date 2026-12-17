from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import UUID, uuid4

from app.domain.enums import DeliveryStatus, NotificationChannel


@dataclass(kw_only=True)
class Notification:
    id: UUID = field(default_factory=uuid4)

    # Переменные из Kafka
    event_id: UUID
    project_id: str  # ID проекта-источника
    recipient_id: str
    channel: NotificationChannel
    text: str = field(repr=False)

    status: DeliveryStatus = DeliveryStatus.PENDING
    attempts: int = 0
    next_attempt_at: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )

    def is_ready_for_delivery(self, now: datetime) -> bool:
        return (
            self.status == DeliveryStatus.PENDING
            and self.next_attempt_at <= now
        )