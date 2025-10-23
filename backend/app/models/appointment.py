from __future__ import annotations
from datetime import datetime
from sqlalchemy import ForeignKey, DateTime, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class Appointment(Base):
    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(primary_key=True)
    patient_id: Mapped[int] = mapped_column(ForeignKey("patients.id", ondelete="CASCADE"), index=True)
    provider_id: Mapped[int] = mapped_column(ForeignKey("providers.id", ondelete="CASCADE"), index=True)
    availability_id: Mapped[int | None] = mapped_column(ForeignKey("provider_availability.id", ondelete="SET NULL"), nullable=True)

    start_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    end_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    status: Mapped[str] = mapped_column(String(32), default="booked")  # booked|cancelled|completed|no_show
    reason: Mapped[str | None] = mapped_column(String(255), nullable=True)
    send_reminders: Mapped[bool] = mapped_column(Boolean, default=True)

    patient: Mapped["PatientProfile"] = relationship(back_populates="appointments")
    provider: Mapped["ProviderProfile"] = relationship(back_populates="appointments")
    availability: Mapped["ProviderAvailability"] = relationship(back_populates="appointments")
