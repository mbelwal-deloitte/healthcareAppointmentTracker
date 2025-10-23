from sqlalchemy import Column, Integer, ForeignKey, Date, Time, UniqueConstraint
from sqlalchemy.orm import relationship
from app.db.base import Base


class Availability(Base):
    __tablename__ = "availabilities"

    id = Column(Integer, primary_key=True, index=True)
    provider_id = Column(Integer, ForeignKey("providers.id", ondelete="CASCADE"), nullable=False)
    date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)

    provider = relationship("Provider", back_populates="availabilities")

    __table_args__ = (
        UniqueConstraint("provider_id", "date", "start_time", "end_time", name="uq_provider_slot"),
    )
