from __future__ import annotations
from datetime import datetime, timedelta, timezone
from celery import Celery
from app.core.config import settings

celery_app = Celery("reminder", broker=settings.REDIS_URL, backend=settings.REDIS_URL)


@celery_app.task
def send_appointment_reminder(appointment_id: int, channel: str = "email") -> None:
    # In production, lookup appointment and send via selected channel
    print(f"Sending {channel} reminder for appointment {appointment_id}")


@celery_app.task
def schedule_daily_reminders() -> None:
    now = datetime.now(timezone.utc)
    print(f"Scheduler tick at {now.isoformat()}")
    # Query upcoming appointments in next 24h and enqueue reminders
