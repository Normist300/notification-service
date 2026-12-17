from enum import StrEnum

class DeliveryStatus(StrEnum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    SENT = "SENT"
    FAILED = "FAILED"

class NotificationChannel(StrEnum):
    TELEGRAM = "telegram"