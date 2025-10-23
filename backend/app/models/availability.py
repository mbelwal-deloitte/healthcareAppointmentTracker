from __future__ import annotations
from datetime import datetime
from sqlalchemy import ForeignKey, DateTime, Interval, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class ProviderAvailability(Base):
    __tablename__ = "provider_availability"

    id: Mapped[int] = mapped_column(primary_key=True)
    provider_id: Mapped[int] = mapped_column(ForeignKey("providers.id", ondelete="CASCADE"), index=True)
    start_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    end_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    slot_minutes: Mapped[int] = mapped_column(Integer, default=30)

    provider: Mapped["ProviderProfile"] = relationship(back_populates="availabilities")
    appointments: Mapped[list["Appointment"]] = relationship(back_populates="availability")
