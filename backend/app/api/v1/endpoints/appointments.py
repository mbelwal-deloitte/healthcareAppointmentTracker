from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.appointment import Appointment
from app.models.patient import PatientProfile
from app.models.provider import ProviderProfile
from app.schemas.appointment import AppointmentCreate, AppointmentRead, AppointmentUpdate

router = APIRouter()


def _overlaps(a_start: datetime, a_end: datetime, b_start: datetime, b_end: datetime) -> bool:
    return max(a_start, b_start) < min(a_end, b_end)


@router.post("/", response_model=AppointmentRead)
async def create_appointment(
    payload: AppointmentCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    # Basic validation
    if payload.end_time <= payload.start_time:
        raise HTTPException(status_code=400, detail="Invalid time range")

    # Ensure patient/provider exist
    patient = await db.get(PatientProfile, payload.patient_id)
    provider = await db.get(ProviderProfile, payload.provider_id)
    if not patient or not provider:
        raise HTTPException(status_code=404, detail="Patient or provider not found")

    # Check overlapping appointments for provider
    q = await db.execute(
        select(Appointment)
        .where(Appointment.provider_id == payload.provider_id)
        .where(Appointment.status == "booked")
    )
    existing = q.scalars().all()
    for appt in existing:
        if _overlaps(payload.start_time, payload.end_time, appt.start_time, appt.end_time):
            raise HTTPException(status_code=409, detail="Time slot already booked")

    appt = Appointment(
        patient_id=payload.patient_id,
        provider_id=payload.provider_id,
        start_time=payload.start_time,
        end_time=payload.end_time,
        reason=payload.reason,
        send_reminders=payload.send_reminders,
    )
    db.add(appt)
    await db.commit()
    await db.refresh(appt)
    return appt


@router.get("/", response_model=list[AppointmentRead])
async def list_my_appointments(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    # For demo: list all; in prod filter by user role
    res = await db.execute(select(Appointment))
    return res.scalars().all()


@router.patch("/{appointment_id}", response_model=AppointmentRead)
async def update_appointment(
    appointment_id: int,
    payload: AppointmentUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    appt = await db.get(Appointment, appointment_id)
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")

    new_start = payload.start_time or appt.start_time
    new_end = payload.end_time or appt.end_time
    if new_end <= new_start:
        raise HTTPException(status_code=400, detail="Invalid time range")

    if payload.status:
        appt.status = payload.status
    appt.start_time = new_start
    appt.end_time = new_end
    if payload.reason is not None:
        appt.reason = payload.reason
    if payload.send_reminders is not None:
        appt.send_reminders = payload.send_reminders

    await db.commit()
    await db.refresh(appt)
    return appt


@router.delete("/{appointment_id}")
async def cancel_appointment(
    appointment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    appt = await db.get(Appointment, appointment_id)
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    appt.status = "cancelled"
    await db.commit()
    return {"ok": True}
