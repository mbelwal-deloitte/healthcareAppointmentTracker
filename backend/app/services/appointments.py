from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import select, and_, or_
from app.models.appointment import Appointment, AppointmentStatus
from app.models.availability import Availability


def is_slot_available(db: Session, provider_id: int, start_at: datetime, end_at: datetime) -> bool:
    # Check provider availability window exists
    date_only = start_at.date()
    availability_stmt = select(Availability).where(
        Availability.provider_id == provider_id,
        Availability.date == date_only,
        Availability.start_time <= start_at.time(),
        Availability.end_time >= end_at.time(),
    )
    availability = db.execute(availability_stmt).scalars().first()
    if not availability:
        return False

    # Check overlapping appointments
    overlap_stmt = select(Appointment).where(
        Appointment.provider_id == provider_id,
        Appointment.status == AppointmentStatus.scheduled.value,
        or_(
            and_(Appointment.start_at <= start_at, Appointment.end_at > start_at),
            and_(Appointment.start_at < end_at, Appointment.end_at >= end_at),
            and_(Appointment.start_at >= start_at, Appointment.end_at <= end_at),
        ),
    )
    overlap = db.execute(overlap_stmt).scalars().first()
    return overlap is None


def create_appointment(db: Session, *, patient_id: int, provider_id: int, start_at: datetime, end_at: datetime, notes: str | None = None) -> Appointment:
    if not is_slot_available(db, provider_id, start_at, end_at):
        raise ValueError("Requested time slot is not available")

    appt = Appointment(patient_id=patient_id, provider_id=provider_id, start_at=start_at, end_at=end_at, notes=notes)
    db.add(appt)
    db.commit()
    db.refresh(appt)
    return appt


def reschedule_appointment(db: Session, *, appt_id: int, start_at: datetime, end_at: datetime, reason: str | None = None) -> Appointment:
    appt = db.get(Appointment, appt_id)
    if appt is None:
        raise ValueError("Appointment not found")
    if appt.status != AppointmentStatus.scheduled.value:
        raise ValueError("Only scheduled appointments can be rescheduled")
    if not is_slot_available(db, appt.provider_id, start_at, end_at):
        raise ValueError("New time slot is not available")

    appt.start_at = start_at
    appt.end_at = end_at
    appt.status = AppointmentStatus.rescheduled.value
    appt.reschedule_reason = reason
    db.commit()
    db.refresh(appt)
    return appt


def cancel_appointment(db: Session, *, appt_id: int) -> Appointment:
    appt = db.get(Appointment, appt_id)
    if appt is None:
        raise ValueError("Appointment not found")
    if appt.status == AppointmentStatus.cancelled.value:
        return appt
    appt.status = AppointmentStatus.cancelled.value
    db.commit()
    db.refresh(appt)
    return appt
