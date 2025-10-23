from celery import Celery
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.core.config import settings
from app.db.session import SessionLocal
from app.models.appointment import Appointment, AppointmentStatus
from app.models.user import User
import os

celery_app = Celery(
    "appointment_worker",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
)


@celery_app.task
def send_email(recipient: str, subject: str, body: str):
    # Placeholder - integrate with SES/SendGrid in production
    print(f"Sending email to {recipient}: {subject}\n{body}")


@celery_app.task
def schedule_reminders():
    now = datetime.now(timezone.utc)
    in_24h = now + timedelta(hours=24)
    with SessionLocal() as db:
        stmt = select(Appointment).where(
            Appointment.status == AppointmentStatus.scheduled.value,
            Appointment.start_at.between(in_24h, in_24h + timedelta(minutes=5)),
        )
        for appt in db.execute(stmt).scalars().all():
            subject = "Appointment Reminder"
            body = f"Reminder: You have an appointment at {appt.start_at}"
            patient = db.get(User, appt.patient_id)
            recipient = getattr(patient, 'email', 'patient@example.com')
            send_email.delay(recipient, subject, body)
