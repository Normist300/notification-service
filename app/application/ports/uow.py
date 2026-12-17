from types import TracebackType
from typing import Protocol, Self

from app.application.ports.repositories import NotificationRepository


class UnitOfWork(Protocol):
    notifications: NotificationRepository

    async def __aenter__(self) -> Self: ...

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        """
        Откатывает незавершённую транзакцию и закрывает сессию
        """
        ...

    async def commit(self) -> None: ...